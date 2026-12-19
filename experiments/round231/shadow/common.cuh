#include <cuda_runtime.h>
#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
using namespace std;
#define OK(x) do{auto rc=x;if(rc!=cudaSuccess){cerr<<cudaGetErrorString(rc)<<" line "<<__LINE__<<endl;exit(3);}}while(0)
constexpr double pi=3.141592653589793,K0=.20890894205034952,C=12*(1+K0);
struct Mode{double q,v,a,b,cell[5];};
struct Config{int probe;double gamma,kin,pot,sv,source,bx,bw,sx;int M,W,n,full,mirror,test;double width,amp,phi,drive,v,K,H,h,filter;Mode modes[2];};
using Z=double4;
__device__ Z add(Z a,Z b){return {a.x+b.x,a.y+b.y,a.z+b.z,a.w+b.w};}
__device__ Z sub(Z a,Z b){return {a.x-b.x,a.y-b.y,a.z-b.z,a.w-b.w};}
__device__ Z mul(double t,Z a){return {t*a.x,t*a.y,t*a.z,t*a.w};}
__device__ double norm(Z a){return a.x*a.x+a.y*a.y+a.z*a.z+a.w*a.w;}
__device__ int wrap(int p,int m){return p<0?p+m:p>=m?p-m:p;}
__device__ int neighbor(int i,int x,int w,int d,int j,int M,int W){
 return j<2?i-x+wrap(x+(j==0?d:-d),M):x+M*wrap(w+(j==2?d:-d),W);
}
__device__ double profileF(Config c,int x){double v=(2*pi/c.M)*x;return cos(v)+c.mirror*sin(v);}
__device__ double lap(Config c,const double *a,int i,int x,int w){
 double u=a[i],tot=0;
 #pragma unroll
 for(int d=1;d<=5;d+=4){
   double sum=0;
   #pragma unroll
   for(int j=0;j<4;j++)sum+=u-a[neighbor(i,x,w,d,j,c.M,c.W)];
   tot+=(d==1?c.K:c.H)*sum;
 }
 return tot;
}
__device__ double maxblock(double a){
 __shared__ double t[8];int b=threadIdx.x;
 for(int j=16;j>0;j>>=1)a=fmax(a,__shfl_down_sync(0xffffffff,a,j));
 if((b%32)==0)t[b/32]=a;
 __syncthreads();
 double u=b<8?t[b]:0.;
 if(b<32)for(int j=16;j>0;j>>=1)u=fmax(u,__shfl_down_sync(0xffffffff,u,j));
 __syncthreads();return u;
}
__device__ double sumblock(double a){
 __shared__ double t[8];int b=threadIdx.x;
 for(int j=16;j>0;j>>=1)a+=__shfl_down_sync(0xffffffff,a,j);
 if((b%32)==0)t[b/32]=a;
 __syncthreads();
 double u=b<8?t[b]:0.;
 if(b<32)for(int j=16;j>0;j>>=1)u+=__shfl_down_sync(0xffffffff,u,j);
 __syncthreads();return u;
}
__device__ double nonlinear(double s){return s/sqrt(1.+s*s);}
__device__ double deriv(double s){double r=1./sqrt(1.+s*s);return r*r*r;}
__device__ double fifth(double s){return s*s*s*s*s;}
// m is the ordinary residual after subtracting the prescribed source-only solution.
__global__ void fields(Config c,double e,const double*m,const Z*u,Z*s,unsigned long long*peaks){
 int i=blockIdx.x*256+threadIdx.x;
 double bound=0.,drift=0.;
 if(i<c.M*c.W){
  int x=i%c.M,w=i/c.M;
  double field=c.drive*e*profileF(c,x),a=field*c.filter,b=m[i]+a-lap(c,m,i,x,w)/C;
  s[i]={b,nonlinear(b),a,nonlinear(a)};
  Z z=u[i];
  bound=abs(m[i]+field)+sqrt(z.x*z.x+z.y*z.y)+sqrt(z.z*z.z+z.w*z.w);
  drift=abs(m[i]);
  if(!isfinite(bound)||!isfinite(b))bound=1.e100;
 }
 double a=maxblock(bound),b=maxblock(drift);
 if(!threadIdx.x){atomicMax(peaks,(unsigned long long)__double_as_longlong(a));atomicMax(peaks+1,(unsigned long long)__double_as_longlong(b));}
}
struct History{Z*u,*p,*s;double*m,*prev,*force,*future;};
__device__ double real4(Z x,Z y){return x.x*y.x+x.y*y.y+x.z*y.z+x.w*y.w;}
__device__ double sq(double x){return x*x;}
template<int N>struct Report{double v[N];};
template<int N>__device__ void collect(Report<N> x,Report<N>*tmp){
 for(int i=0;i<N;i++){
  double s=sumblock(x.v[i]);
  if(!threadIdx.x)tmp[blockIdx.x].v[i]=s;
 }
}
template<int N>__global__ void collapse(int count,const Report<N>*part,Report<N>*dest){
 for(int j=0;j<N;j++){
  double v=0;
  for(int i=threadIdx.x;i<count;i+=256)v+=part[i].v[j];
  double s=sumblock(v);
  if(!threadIdx.x)dest->v[j]=s;
 }
}
using Angular=Report<7>;using Mean=Report<20>;using Interaction=Report<3>;using Spectrum=Report<2>;
__device__ double taper(double x){return x>=3?0:x<=2?1:.5+.5*cos(pi*(x-2));}
__global__ void launch(Config c,History a,unsigned char*zone){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;
 a.m[i]=a.prev[i]=0;
 Z z={},p={};
 double X=remainder(x*c.h,c.h*c.M),W=remainder(w*c.h,c.h*c.W);
 zone[i]=X*X+W*W>=24.*24.;
 for(int r=0;r<2;r++){
  Mode q=c.modes[r];
  double g=abs(remainder(X-(r?c.bx:-c.bx),c.h*c.M))/c.sx;
  double e=(r?c.source:c.amp)*q.cell[x%5]*taper(g)*exp(-.5*(g*g+sq(W/c.width)));
  double u=e*cos(q.q*W),v=e*sin(q.q*W);
  double y=u*q.a-v*q.b,h=u*q.b+v*q.a;
  if(!r){z.x=u;z.y=v;p.x=y;p.y=h;}else{z.z=u;z.w=v;p.z=y;p.w=h;}
 }
 a.u[i]=z;a.p[i]=p;
}
