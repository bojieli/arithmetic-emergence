#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr double K0=.20890894205034952,K=K0/(REF*REF),W5=1.+K0-K,C=12*(1+K0),A=84.79318771573914,B=35.209983648649875;
const double U[8]={A,B,-B,-A,-A,-B,B,A};
__constant__ double cell[5],probe[5],co[5],si[5];
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"line %d %s\n",__LINE__,cudaGetErrorString(e));exit(2);}}while(0)
using Z=double2;
__device__ Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
__device__ Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
__device__ Z operator*(double a,Z b){return {a*b.x,a*b.y};}
__device__ double cross(Z a,Z b){return a.x*b.y-a.y*b.x;}
__device__ double mag(Z a){return a.x*a.x+a.y*a.y;}
namespace medium {
constexpr int n=SIDE,H=n/2,M=H+1,V=M*n*n,BS=256,NB=(V+BS-1)/BS,NC=7;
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
}
constexpr int n=DETECT,H=n/2,M=H+1,V=M*n*n,BS=256,NB=(V+BS-1)/BS,NC=7;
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
__global__ void receive(const Z*p,Z*prev,const Z*u,Z*prior,const double*s,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z a=p[k],c=u[k],l={},lu={},force={};
 #pragma unroll
 for(int h=0;h<(BLEND?6:4);h++){
  int r=jump(h);
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,r);
   Z diff=a-rotate(p[j],ax,x,r,2);
   l=l+freeweight(h)*diff;
   lu=lu+freeweight(h)*(c-rotate(u[j],ax,x,r,2));
   force=force+(interaction(h)*(s[k]+s[j]))*diff;
  }
 }
 prev[k]=2.*a-prev[k]+.04*(fp*a-l);
 prior[k]=2.*c-prior[k]+.04*(fp*c-lu+force);
}
__device__ double warpSum(double x){
 for(int k=16;k;k/=2)x+=__shfl_down_sync(0xffffffff,x,k);
 return x;
}
__global__ void measure(const Z*p,const Z*prev,const Z*u,const Z*prior,const double*s,double*partial,int center){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  int pos=cent(wrap(w-center));
  d[0]=cross(p[k],prev[k])/.2;
  d[1]=(cross(u[k],prev[k])+cross(p[k],prior[k]))/.2;
  d[2]=d[0]*.2*pos;d[3]=d[1]*.2*pos;
  #pragma unroll
  for(int h=0;h<(BLEND?6:4);h++){
   int r=jump(h),j=neighbor(x,y,w,2,r);
   double a=.1*(cent(wrap(wrap(w+r)-center))-pos);
   d[4]+=a*freeweight(h)*cross(p[k],p[j]);
   d[5]+=a*(freeweight(h)*(cross(u[k],p[j])+cross(p[k],u[j]))
     -interaction(h)*(s[k]+s[j])*cross(p[k],p[j]));
  }
  d[6]=d[0]*.5*(s[neighbor(x,y,w,2,5)]-s[neighbor(x,y,w,2,-5)]);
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
__global__ void project(const double*m,double*s,int d){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=medium::wrap(cent(k/M%n)),w=medium::wrap(d+cent(k/M/n));
 int j=x+medium::M*(y+medium::n*w);
 double ell=0.;
 #pragma unroll
 for(int h=0;h<4;h++){
  #pragma unroll
  for(int ax=0;ax<3;ax++)ell+=freeweight(h)*(m[j]-m[medium::neighbor(x,y,w,ax,jump(h))]);
 }
 s[k]=m[j]-ell/C;
}
int main(){
 int T,cases;double amp,width,phase,b,ar,ai,br,bi,ac[5],bc[5],cc[5],ss[5];
 if(scanf("%d%d%lf%lf%lf%lf%lf%lf%lf%lf",&T,&cases,&amp,&width,&phase,&b,&ar,&ai,&br,&bi)!=10)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 for(double&x:bc)if(scanf("%lf",&x)!=1)return 1;
 for(int z=0;z<5;z++){cc[z]=cos(2*M_PI*z/5);ss[z]=sin(2*M_PI*z/5);}
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));OK(cudaMemcpyToSymbol(probe,bc,sizeof(bc)));
 OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
 constexpr size_t A0=medium::V;
 constexpr int blocks=medium::NB,length=40*REF+2;
 Z*q=(Z*)alloc(2*A0),*p=(Z*)alloc(2*A0),*z=(Z*)alloc(2ULL*V),*past=(Z*)alloc(2ULL*V),*u=(Z*)alloc(2ULL*V),*v=(Z*)alloc(2ULL*V);
 double*m=alloc(A0),*prior=alloc(A0),*out=alloc(A0),*s=alloc(V);
 double*partial=alloc(NC*NB),*output=alloc(length*NC);
 vector<double> host(length*NC);
 medium::init<<<blocks,BS>>>(q,p,0,width,amp,phase,ar,ai,true);
 OK(cudaMemset(m,0,8*A0));OK(cudaMemset(prior,0,8*A0));
 auto step=[&](int t){
  double fp=-.8+.2*log(fabs(U[t%8]));
  medium::emit<<<blocks,BS>>>(q,p,out,fp);
  medium::neutral<<<blocks,BS>>>(m,prior,out,nullptr,fp);
  swap(q,p);swap(m,prior);
 };
 for(int t=0;t<T;t++)step(t);
 double*save=(double*)malloc(48*A0);
 if(!save)return 8;
 auto checkpoint=[&](bool restore){
  size_t offset=0;
  auto copy=[&](auto ptr){
   if(restore)OK(cudaMemcpy(ptr,save+offset,A0*sizeof(*ptr),cudaMemcpyHostToDevice));
   else OK(cudaMemcpy(save+offset,ptr,A0*sizeof(*ptr),cudaMemcpyDeviceToHost));
   offset+=A0*sizeof(*ptr)/8;
  };
  copy(q);copy(p);copy(m);copy(prior);
 };
 checkpoint(false);fprintf(stderr,"ready at t %d\n",T);
 for(int i=0;i<cases;i++){
  int d;if(scanf("%d",&d)!=1)return 2;
  if(i)checkpoint(true);
  init<<<NB,BS>>>(z,past,0,5.*REF,b,0.,br,bi,false);
  OK(cudaMemset(u,0,16ULL*V));OK(cudaMemset(v,0,16ULL*V));
  for(int t=0;t<length;t++){
   project<<<NB,BS>>>(m,s,d);
   measure<<<NB,BS>>>(z,past,u,v,s,partial,0);
   reduce<<<NC,BS>>>(partial,output+t*NC);
   if(t==length-1)break;
   receive<<<NB,BS>>>(z,past,u,v,s,-.8+.2*log(fabs(U[(t+T)%8])));
   swap(z,past);swap(u,v);
   step(t+T);
  }
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"station %d\n",d);
 }
 free(save);
}
