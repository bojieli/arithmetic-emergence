#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int n=600,H=n/2,M=H+1,V=M*n*n,BS=256,NB=(V+BS-1)/BS,NC=11;
constexpr double K=.20890894205034952,W5=1.,C=12*(1+K),A=84.79318771573914,B=35.209983648649875;
const double U[8]={A,B,-B,-A,-A,-B,B,A};
__constant__ double cell[5],probe[5],co[5],si[5];
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"line %d %s\n",__LINE__,cudaGetErrorString(e));exit(2);}}while(0)
using Z=double2;
__device__ Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
__device__ Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
__device__ Z operator*(double a,Z b){return {a*b.x,a*b.y};}
__device__ double cross(Z a,Z b){return a.x*b.y-a.y*b.x;}
__device__ double mag(Z a){return a.x*a.x+a.y*a.y;}
__device__ int wrap(int i){return i<0?i+n:i>=n?i-n:i;}
__device__ int cent(int i){return i>H?i-n:i;}
__device__ int neighbor(int x,int y,int w,int axis,int hop){
 if(axis==0){
  x+=hop;
  if(x<0||x>H){x=x<0?-x:n-x;y=y? n-y:0;}
 }else if(axis==1)y=wrap(y+hop);
 else w=wrap(w+hop);
 return x+M*(y+n*w);
}
__device__ Z rotate(Z a,int axis,int x,int hop,int harmonic){
 if(axis!=1||abs(hop)==5)return a;
 int j=(50+hop*(x%5)*harmonic)%5;
 return {co[j]*a.x-si[j]*a.y,si[j]*a.x+co[j]*a.y};
}
__device__ int jump(int h){int l=h<2?1:h<4?5:4;return h%2?-l:l;}
__device__ double freeweight(int h){return h<2?K:h<4?W5:0;}
__device__ double interaction(int h){return BLEND?(h<2?.8*K:h<4?0.:.2*K):freeweight(h);}
__global__ void init(Z*q,Z*p,int d,double width,double amp,double phase,double re,double im,bool source){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=cent(k/M%n),w=cent(wrap(k/M/n-d));
 double r=.2*sqrt(double(x*x+y*y+w*w))/width;
 double val=amp*(source?cell[x%5]:probe[x%5])*exp(-.5*r*r);
 if(r>2.5)val*=r>=3?0.:.5+.5*cos(2*M_PI*(r-2.5));
 Z a={val*cos(phase*w),val*sin(phase*w)};
 q[k]=a;p[k]={a.x*re-a.y*im,a.x*im+a.y*re};
}
__device__ double dotp(Z a,Z b){return a.x*b.x+a.y*b.y;}
__device__ double L0(const double*v,int k,int x,int y,int w){
 double a=0;
 #pragma unroll
 for(int h=0;h<4;h++){
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,jump(h));
   a+=freeweight(h)*(v[k]-v[j]);
  }
 }
 return a;
}
__global__ void filter(const double*m,const double*M3,double*s,double*t){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double a=m[k]-L0(m,k,x,y,w)/C;
 s[k]=a;t[k]=M3[k]-L0(M3,k,x,y,w)/C-.5*a*a*a;
}
template<bool dual>
__global__ void evolve(const Z*q,Z*prev,const Z*r,Z*prior,const Z*p,Z*old,const Z*u,Z*last,const Z*v,Z*before,
      const double*s,const double*t,double*b0,double*b2,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z Fq={},Fr={},Fp={},Fu={},Fv={};
 double m=0.,m2=0.;
 #pragma unroll 1
 for(int h=0;h<(BLEND?6:4);h++){
  int step=jump(h);
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,step);
   double a=freeweight(h),b=interaction(h),z=s[k]+s[j],d=s[k]-s[j];
   Z dq=q[k]-rotate(q[j],ax,x,step,1),dr=r[k]-rotate(r[j],ax,x,step,1);
   Fq=Fq-a*dq;Fr=Fr-a*dr+(b*z)*dq;
   m+=.25*b*mag(dq);
   m2+=b*(z*d+.5*d*d+.5*dotp(dq,dr));
   if(dual){
    Z dp=p[k]-rotate(p[j],ax,x,step,2),du=u[k]-rotate(u[j],ax,x,step,2),dv=v[k]-rotate(v[j],ax,x,step,2);
    Fp=Fp-a*dp;Fu=Fu-a*du+(b*z)*dp;
    Fv=Fv-a*dv+(b*z)*du+(b*(t[k]+t[j]))*dp;
    m+=.25*b*mag(dp);m2+=.5*b*dotp(dp,du);
   }
  }
 }
 prev[k]=2.*q[k]-prev[k]+.04*(fp*q[k]+Fq);
 prior[k]=2.*r[k]-prior[k]+.04*(fp*r[k]+Fr);
 if(dual){
  old[k]=2.*p[k]-old[k]+.04*(fp*p[k]+Fp);
  last[k]=2.*u[k]-last[k]+.04*(fp*u[k]+Fu);
  before[k]=2.*v[k]-before[k]+.04*(fp*v[k]+Fv);
 }
 b0[k]=m;b2[k]=m2-1.5*s[k]*s[k]*m;
}
__global__ void meanstep(const double*m,double*prev,const double*b,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 prev[k]=2.*m[k]-prev[k]+.04*(fp*m[k]-L0(m,k,x,y,w)+b[k]-L0(b,k,x,y,w)/C);
}
__device__ double warpSum(double x){
 for(int k=16;k;k/=2)x+=__shfl_down_sync(0xffffffff,x,k);
 return x;
}
__global__ void measure(const Z*p,const Z*old,const Z*u,const Z*last,const Z*v,const Z*before,const double*s,const double*t,double*partial,int center){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  int pos=cent(wrap(w-center));
  d[0]=cross(p[k],old[k])/.2;
  d[1]=(cross(u[k],old[k])+cross(p[k],last[k]))/.2;
  d[2]=(cross(v[k],old[k])+cross(p[k],before[k])+cross(u[k],last[k]))/.2;
  for(int c=0;c<3;c++)d[c+3]=d[c]*.2*pos;
  #pragma unroll
  for(int h=0;h<(BLEND?6:4);h++){
   int r=jump(h),j=neighbor(x,y,w,2,r);
   double a=.1*(cent(wrap(wrap(w+r)-center))-pos),l=freeweight(h),b=interaction(h),z=s[k]+s[j];
   double i0=cross(p[k],p[j]),i2=cross(u[k],p[j])+cross(p[k],u[j]),i4=cross(v[k],p[j])+cross(p[k],v[j])+cross(u[k],u[j]);
   d[6]+=a*l*i0;
   d[7]+=a*(l*i2-b*z*i0);
   d[8]+=a*(l*i4-b*z*i2-b*(t[k]+t[j])*i0);
  }
  int a=neighbor(x,y,w,2,5),b=neighbor(x,y,w,2,-5);
  d[9]=.5*d[0]*(s[a]-s[b]);
  d[10]=.5*(d[0]*(t[a]-t[b])+d[1]*(s[a]-s[b]));
  for(int c=0;c<NC;c++)d[c]*=x&&x<H?2.:1.;
 }
 __shared__ double tmp[NC][BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 #pragma unroll
 for(int c=0;c<NC;c++){
  double val=warpSum(d[c]);
  if(lane==0)tmp[c][warp]=val;
 }
 __syncthreads();
 if(!warp){
  #pragma unroll
  for(int c=0;c<NC;c++){
   double v=warpSum(lane<BS/32?tmp[c][lane]:0.);
   if(!lane)partial[c*NB+blockIdx.x]=v;
  }
 }
}
__global__ void reduce(const double*partial,double*out){
 int c=blockIdx.x;double v=0;
 for(int i=threadIdx.x;i<NB;i+=BS)v+=partial[c*NB+i];
 v=warpSum(v);
 __shared__ double s[BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 if(!lane)s[warp]=v;
 __syncthreads();
 if(!warp){v=warpSum(lane<BS/32?s[lane]:0.);if(!lane)out[c]=v;}
}
double* alloc(size_t count){
 double*p;
 OK(cudaMalloc(&p,count*sizeof(double)));
 return p;
}
int main(){
 int T,cases;double amp,width,phase,b,ar,ai,br,bi,ac[5],bc[5],cc[5],ss[5];
 if(scanf("%d%d%lf%lf%lf%lf%lf%lf%lf%lf",&T,&cases,&amp,&width,&phase,&b,&ar,&ai,&br,&bi)!=10)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 for(double&x:bc)if(scanf("%lf",&x)!=1)return 1;
 for(int z=0;z<5;z++){cc[z]=cos(2*M_PI*z/5);ss[z]=sin(2*M_PI*z/5);}
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));OK(cudaMemcpyToSymbol(probe,bc,sizeof(bc)));
 OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
 auto zs=[](){return (Z*)alloc(2*V);};
 Z*q=zs(),*prev=zs(),*r=zs(),*prior=zs(),*p=zs(),*old=zs(),*u=zs(),*last=zs(),*v=zs(),*before=zs();
 Z*sq=zs(),*sp=zs(),*sr=zs(),*sn=zs();
 double*m=alloc(V),*mp=alloc(V),*M3=alloc(V),*M3p=alloc(V),*b0=alloc(V),*b2=alloc(V),*s=alloc(V),*t=alloc(V);
 double*a1=alloc(V),*a2=alloc(V),*a3=alloc(V),*a4=alloc(V);
 double*partial=alloc(NC*NB),*output=alloc(42*NC);
 vector<double> host(42*NC);
 auto clearSource=[&](){
  for(auto f:{q,prev,r,prior})OK(cudaMemset(f,0,16ULL*V));
  for(auto f:{m,mp,M3,M3p})OK(cudaMemset(f,0,8ULL*V));
 };
 clearSource();
 init<<<NB,BS>>>(q,prev,0,width,amp,phase,ar,ai,true);
 auto step=[&](int tick,bool dual){
  double fp=-.8+.2*log(fabs(U[tick%8]));
  if(dual){
   evolve<true><<<NB,BS>>>(q,prev,r,prior,p,old,u,last,v,before,s,t,b0,b2,fp);
   swap(p,old);swap(u,last);swap(v,before);
  }else{
   evolve<false><<<NB,BS>>>(q,prev,r,prior,p,old,u,last,v,before,s,t,b0,b2,fp);
  }
  meanstep<<<NB,BS>>>(m,mp,b0,fp);
  meanstep<<<NB,BS>>>(M3,M3p,b2,fp);
  swap(q,prev);swap(r,prior);swap(m,mp);swap(M3,M3p);
 };
 for(int tick=0;tick<T;tick++){
  filter<<<NB,BS>>>(m,M3,s,t);
  step(tick,false);
 }
 auto copy=[&](bool save){
  auto z=[&](auto a,auto b){OK(cudaMemcpy(save?a:b,save?b:a,sizeof(*a)*V,cudaMemcpyDeviceToDevice));};
  z(sq,q);z(sp,prev);z(sr,r);z(sn,prior);z(a1,m);z(a2,mp);z(a3,M3);z(a4,M3p);
 };
 copy(true);
 for(int i=0;i<=cases;i++){
  int d=0;
  if(i){
   if(scanf("%d",&d)!=1)return 2;
   copy(false);
  }else clearSource();
  init<<<NB,BS>>>(p,old,d,5.,b,0.,br,bi,false);
  for(auto f:{u,last,v,before})OK(cudaMemset(f,0,16ULL*V));
  for(int index=0;index<42;index++){
   filter<<<NB,BS>>>(m,M3,s,t);
   measure<<<NB,BS>>>(p,old,u,last,v,before,s,t,partial,d);
   reduce<<<NC,BS>>>(partial,output+index*NC);
   if(index<41)step(T+index,true);
  }
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
 }
}
