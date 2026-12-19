#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
using namespace std;
constexpr unsigned n=SIDE,d=REF,V=n*n*n,BS=256,NB=(V+BS-1)/BS;
static_assert(1ull*n*n*n<2147483647);
constexpr double K0=.20890894205034952,K=K0/(d*d),H=1+K0-K,C=12*(1+K0);
#define OK(f) do{auto err=(f);if(err){fprintf(stderr,"error at %d %s\n",__LINE__,cudaGetErrorString(err));exit(2);}}while(0)
__constant__ int shift[5];
__device__ int bad;
__device__ unsigned nbr(unsigned i,int axis,int j){
 unsigned stride=axis==0?1:axis==1?n:n*n;
 int coord=i/stride%n;
 int step=coord+j;
 if(step<0)j+=n;
 if(step>=int(n))j-=n;
 return i+j*stride;
}
__device__ double fil(const double*x,unsigned i){
 double t=0;
 for(int axis=0;axis<3;axis++)
  t+=K*(x[nbr(i,axis,1)]+x[nbr(i,axis,-1)])+H*(x[nbr(i,axis,5)]+x[nbr(i,axis,-5)]);
 return .5*x[i]+t/C;
}
__global__ void start(double*q,double*p,double A){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int x=i%n,y=i/n%n,w=i/n/n;
 double f=x%5||y%5?0:A*pow(cospi(double(x)/n)*cospi(double(y)/n)*cospi(double(w)/n),12.);
 for(size_t z=0;z<5;z++)p[z*V+i]=q[z*V+i]=z?0.:f;
}
__global__ void meanq(const double*q,double*a){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 double s=0;for(size_t z=0;z<5;z++)s+=q[z*V+i];
 a[i]=s*.2;
}
__global__ void filter(const double*a,double*s){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i<V)s[i]=fil(a,i);
}
__global__ void step(const double*q,double*p,const double*a,const double*s,double*F,double gain,bool nonlinear){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 double t=s[i],inv=rsqrt(1.+t*t),b=t*inv,ar=a[i],U=0,E=0;
 double x[5],L[5]={},f[5]={};
 for(size_t z=0;z<5;z++)x[z]=q[z*V+i];
 int r=shift[i%5];
 #pragma unroll 1
 for(int j=0;j<6;j++){
  int h=(j<2?1:j<4?4:5)*(j%2?-1:1);
  double mass=j<2?K:j<4?0.:H,weight=j<2?.8*K:j<4?.2*K:0.;
  #pragma unroll
  for(int axis=0;axis<3;axis++){
   unsigned l=nbr(i,axis,h);
   double v=s[l],mu=b+v*rsqrt(1.+v*v),ds=t-v,da=ar-a[l];
   U+=mass*mu*ds;E+=.5*mass*ds*ds;
   int rotation=axis==1?(h*r+25)%5:0;
   #pragma unroll
   for(int z=0;z<5;z++){
    double dq=x[z]-q[size_t((z+rotation)%5)*V+l],dc=dq-da;
    L[z]+=mass*dq;
    f[z]+=weight*mu*dc;
    E+=.1*weight*dc*dc;
   }
  }
 }
 F[i]=nonlinear?.032*(U+inv*inv*inv*E)-t*t*t*t*t/(d*d*d*d):0.;
 for(size_t z=0;z<5;z++){
  size_t l=z*V+i;
  p[l]=gain*x[z]-p[l]+.04*(-L[z]+(nonlinear?.032*f[z]:0.));
 }
}
__global__ void finish(double*p,const double*F){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 double t=.04*fil(F,i);
 for(size_t z=0;z<5;z++){
  double v=p[z*V+i]+t;
  if(!isfinite(v)||fabs(v)>1.)atomicExch(&bad,1);
  p[z*V+i]=v;
 }
}
int main(){
 size_t free,total;OK(cudaMemGetInfo(&free,&total));
 size_t bytes=8ull*V;
 fprintf(stderr,"free %zu need %zu\n",free,13*bytes);if(13*bytes>.93*free)return 1;
 double*q,*p,*a,*s,*F;
 OK(cudaMalloc(&q,5*bytes));OK(cudaMalloc(&p,5*bytes));OK(cudaMalloc(&a,bytes));OK(cudaMalloc(&s,bytes));OK(cudaMalloc(&F,bytes));
 char tag[8];double A;int nl;
 while(scanf("%5s%lf%d",tag,&A,&nl)==3){
  int sh[5];for(int i=0;i<5;i++)sh[i]=tag[i]-'0';
  OK(cudaMemcpyToSymbol(shift,sh,sizeof(sh)));
  start<<<NB,BS>>>(q,p,A);fprintf(stderr,"start %s %.4f %d\n",tag,A,nl);
  for(int t=0;t<160*d+2;t++){
   double gain=1.968+.008*log(t%4==1||t%4==2?35.209983648649875:84.79318771573914);
   meanq<<<NB,BS>>>(q,a);filter<<<NB,BS>>>(a,s);
   step<<<NB,BS>>>(q,p,a,s,F,gain,nl);finish<<<NB,BS>>>(p,F);swap(q,p);
   int T=20*d,k=(t+1+2)/T;
   if(k&&abs(t+1-k*T)<=2){
    double val;OK(cudaMemcpy(&val,q,8,cudaMemcpyDeviceToHost));
    printf("%s %.6g %d %d %d %.17g\n",tag,A,nl,k*4,t+1-k*T,val/A);
   }
   if((t+1)%T==2){
    int fault;OK(cudaMemcpyFromSymbol(&fault,bad,4));if(fault)return 4;
    fflush(stdout);fprintf(stderr,"time %d\n",4*k);
   }
  }
 }
}
