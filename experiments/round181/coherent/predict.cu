#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int n=600,H=n/2,M=H+1,V=M*n*n,BS=256,NB=(V+BS-1)/BS,NC=14;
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
__global__ void emit(const Z*q,Z*prev,double*b,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z a=q[k],l={0.,0.};double output=0.;
 #pragma unroll
 for(int h=0;h<(BLEND?6:4);h++){
  int r=jump(h);
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,r);
   Z diff=a-rotate(q[j],ax,x,r,1);
   l=l+freeweight(h)*diff;
   output+=interaction(h)*mag(diff);
  }
 }
 b[k]=.25*output;
 prev[k]=2.*a-prev[k]+.04*(fp*a-l);
}
__global__ void neutral(const double*m,double*prior,const double*b,double*s,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double l=0.,lb=0.;
 #pragma unroll
 for(int h=0;h<4;h++){
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,jump(h));
   l+=freeweight(h)*(m[k]-m[j]);
   lb+=freeweight(h)*(b[k]-b[j]);
  }
 }
 prior[k]=2*m[k]-prior[k]+.04*(fp*m[k]-l+b[k]-lb/C);
 if(s)s[k]=m[k]-l/C;
}
__device__ Z cj(Z z){return {z.x,-z.y};}
__device__ Z prod(Z a,Z b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
__global__ void interference(const Z*q,const Z*p,Z*b){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z a=q[k],c=p[k],out={};
 #pragma unroll
 for(int h=0;h<(BLEND?6:4);h++){
  int r=jump(h);
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,r);
   Z dq=a-rotate(q[j],ax,x,r,1);
   Z dp=c-rotate(p[j],ax,x,r,1);
   out=out+interaction(h)*prod(dp,cj(dq));
  }
 }
 b[k]=.25*out;
}
__global__ void crossmean(const Z*m,Z*prior,const Z*b,Z*s,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z l={},lb={};
 #pragma unroll
 for(int h=0;h<4;h++){
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,jump(h));
   l=l+freeweight(h)*(m[k]-m[j]);
   lb=lb+freeweight(h)*(b[k]-b[j]);
  }
 }
 prior[k]=2.*m[k]-prior[k]+.04*(fp*m[k]-l+b[k]-(1./C)*lb);
 s[k]=m[k]-(1./C)*l;
}
__global__ void receive(const Z*q,const Z*p,Z*prev,const Z*r,Z*old,const Z*u,Z*prior,const Z*v,Z*before,const double*s,const Z*c,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z lp={},lr={},lu={},lv={},copy={},exc={},neg={};
 #pragma unroll 1
 for(int h=0;h<(BLEND?6:4);h++){
  int step=jump(h);
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,step);
   Z dp=p[k]-rotate(p[j],ax,x,step,1),dq=q[k]-rotate(q[j],ax,x,step,1);
   double a=freeweight(h),b=interaction(h);
   lp=lp+a*dp;
   lr=lr+a*(r[k]-rotate(r[j],ax,x,step,1));
   lu=lu+a*(u[k]-rotate(u[j],ax,x,step,1));
   lv=lv+a*(v[k]-rotate(v[j],ax,x,step,1));
   copy=copy+(b*(s[k]+s[j]))*dp;
   exc=exc+b*prod(c[k]+c[j],dq);
   neg=neg+b*prod(cj(c[k]+c[j]),dq);
  }
 }
 prev[k]=2.*p[k]-prev[k]+.04*(fp*p[k]-lp);
 old[k]=2.*r[k]-old[k]+.04*(fp*r[k]-lr+copy);
 prior[k]=2.*u[k]-prior[k]+.04*(fp*u[k]-lu+exc);
 before[k]=2.*v[k]-before[k]+.04*(fp*v[k]-lv+neg);
}
__device__ double warpSum(double x){
 for(int k=16;k;k/=2)x+=__shfl_down_sync(0xffffffff,x,k);
 return x;
}
__global__ void measure(const Z*p,const Z*prev,const Z*r,const Z*old,const Z*u,const Z*prior,const Z*v,double*partial,int center){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  int pos=cent(wrap(w-center));
  d[0]=mag(p[k]);d[1]=mag(r[k]);d[2]=mag(r[k]+u[k]);d[3]=mag(v[k]);d[4]=mag(u[k]);
  d[5]=cross(p[k],prev[k])/.2;
  d[6]=(cross(r[k],prev[k])+cross(p[k],old[k]))/.2;
  d[7]=(cross(u[k],prev[k])+cross(p[k],prior[k]))/.2;
  for(int i=0;i<3;i++)d[8+i]=d[5+i]*.2*pos;
  #pragma unroll
  for(int h=0;h<4;h++){
   int step=jump(h),j=neighbor(x,y,w,2,step);
   double a=.1*freeweight(h)*(cent(wrap(wrap(w+step)-center))-pos);
   d[11]+=a*cross(p[k],p[j]);
   d[12]+=a*(cross(r[k],p[j])+cross(p[k],r[j]));
   d[13]+=a*(cross(u[k],p[j])+cross(p[k],u[j]));
  }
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
Z* zs(){return (Z*)alloc(2*V);}
int main(){
 int T,cases;double amp,phase,b,ar,ai,br,bi,ac[5],cc[5],ss[5];
 if(scanf("%d%d%lf%lf%lf%lf%lf%lf%lf",&T,&cases,&amp,&phase,&b,&ar,&ai,&br,&bi)!=9)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 for(int z=0;z<5;z++){cc[z]=cos(2*M_PI*z/5);ss[z]=sin(2*M_PI*z/5);}
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));OK(cudaMemcpyToSymbol(probe,ac,sizeof(ac)));
 OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
 Z*q=zs(),*past=zs(),*p=zs(),*prev=zs(),*r=zs(),*old=zs(),*u=zs(),*prior=zs(),*v=zs(),*before=zs();
 Z*mc=zs(),*last=zs(),*bc=zs(),*sc=zs(),*sq=zs(),*sp=zs();
 double*m=alloc(V),*mp=alloc(V),*out=alloc(V),*s=alloc(V),*sm=alloc(V),*sn=alloc(V);
 double*partial=alloc(NC*NB),*output=alloc(NC);
 vector<double> host(NC);
 init<<<NB,BS>>>(q,past,0,12.,amp,phase,ar,ai,true);
 OK(cudaMemset(m,0,8ULL*V));OK(cudaMemset(mp,0,8ULL*V));
 for(int t=0;t<T;t++){
  double fp=-.8+.2*log(fabs(U[t%8]));
  emit<<<NB,BS>>>(q,past,out,fp);
  neutral<<<NB,BS>>>(m,mp,out,nullptr,fp);
  swap(q,past);swap(m,mp);
 }
 OK(cudaMemcpy(sq,q,16ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(sp,past,16ULL*V,cudaMemcpyDeviceToDevice));
 OK(cudaMemcpy(sm,m,8ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(sn,mp,8ULL*V,cudaMemcpyDeviceToDevice));
 for(int i=0;i<cases;i++){
  int d;if(scanf("%d",&d)!=1)return 2;
  if(i){
   OK(cudaMemcpy(q,sq,16ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(past,sp,16ULL*V,cudaMemcpyDeviceToDevice));
   OK(cudaMemcpy(m,sm,8ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(mp,sn,8ULL*V,cudaMemcpyDeviceToDevice));
  }
  init<<<NB,BS>>>(p,prev,d,5.,b,0.,br,bi,false);
  for(Z*field:{r,old,u,prior,v,before,mc,last})OK(cudaMemset(field,0,16ULL*V));
  for(int t=T;t<T+40;t++){
   double fp=-.8+.2*log(fabs(U[t%8]));
   emit<<<NB,BS>>>(q,past,out,fp);
   neutral<<<NB,BS>>>(m,mp,out,s,fp);
   interference<<<NB,BS>>>(q,p,bc);
   crossmean<<<NB,BS>>>(mc,last,bc,sc,fp);
   receive<<<NB,BS>>>(q,p,prev,r,old,u,prior,v,before,s,sc,fp);
   swap(q,past);swap(m,mp);swap(mc,last);swap(p,prev);swap(r,old);swap(u,prior);swap(v,before);
  }
  measure<<<NB,BS>>>(p,prev,r,old,u,prior,v,partial,d);
  reduce<<<NC,BS>>>(partial,output);
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
 }
}
