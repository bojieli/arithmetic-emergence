#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
constexpr int n=LENGTH*DENS,H=n/2,M=H+1,V=M*n*n,BS=256,NB=(V+BS-1)/BS,NC=12;
constexpr double dt=1./SUB,d2=dt*dt;
constexpr int endstep=64*STRETCH*SUB,readsteps=8*STRETCH*SUB;
using Z=double2;
struct Means {double *f[6];};
struct Params{double alpha,beta,W,m1,m2,carrier,gauge,gaugeY,nu[3],E[6];};
__constant__ Params P;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"line %d %s\n",__LINE__,cudaGetErrorString(e));exit(2);}}while(0)
__device__ Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
__device__ Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
__device__ Z operator*(double a,Z b){return {a*b.x,a*b.y};}
__device__ double cross(Z a,Z b){return a.x*b.y-a.y*b.x;}
__device__ double norm2(Z a){return a.x*a.x+a.y*a.y;}
__device__ int wrap(int i){return i<0?i+n:i>=n?i-n:i;}
__device__ int cent(int i){return i>H?i-n:i;}
__device__ int fold(int i){return i<0?-i:i>H?n-i:i;}
__device__ int neighbor(int k,int x,int y,int w,int axis,int h){
 if(!axis)return k+fold(x+h)-x;
 if(axis==1)return k+M*(wrap(y+h)-y);
 return k+M*n*(wrap(w+h)-w);
}
__device__ int step(int t){return t==0?1:t==1?-1:t==2?2:-2;}
__device__ double weight(int t){return (t<2?4./3:-1./12)*DENS*DENS/(STRETCH*STRETCH);}
__device__ Z grad(const Z*u,int k,int w){
 int a=wrap(w+1),b=wrap(w-1),c=wrap(w+2),d=wrap(w-2);
 return (DENS/(12.*STRETCH))*(8.*(u[k+M*n*(a-w)]-u[k+M*n*(b-w)])-(u[k+M*n*(c-w)]-u[k+M*n*(d-w)]));
}
__device__ Z gy(const Z*u,int k,int w){
 int a=wrap(w+1),b=wrap(w-1),c=wrap(w+2),d=wrap(w-2);
 return (DENS/(12.*STRETCH))*(8.*(u[k+M*(a-w)]-u[k+M*(b-w)])-(u[k+M*(c-w)]-u[k+M*(d-w)]));
}
__global__ void init(Z*a,double width,double amp,double phase,double side){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=cent(k/M%n),w=cent(k/M/n);
 double r=sqrt(double(x*x+y*y+w*w))/(width*DENS);
 double f=r>=3?0.:amp*exp(-.5*r*r)*(r<=2.5?1.:.5+.5*cos(2*M_PI*(r-2.5)));
 a[k]={f*cos((phase*w+side*y)/DENS),f*sin((phase*w+side*y)/DENS)};
}
template<bool initial>
__global__ void source(const Z*q,Z*old,Means mean,Means prior,double omega){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z A=q[k],l={};double g=0.;
 #pragma unroll
 for(int t=0;t<4;t++){
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(k,x,y,w,ax,step(t));Z dif=q[j]-A;
   l=l+weight(t)*dif;g+=.5*weight(t)*norm2(dif);
  }
 }
 Z der=grad(q,k,w);double z=P.carrier;
 g+=z*z*norm2(A)+2*z*cross(A,der);
 l=l+(2*z)*Z{-der.y,der.x}-(z*z)*A;
 Z F=P.alpha*(P.W*l-P.m1*A);
 if(initial)old[k]=A+dt*omega*Z{A.y,-A.x}+.5*d2*F;
 else old[k]=2.*A-old[k]+d2*F;
 #pragma unroll 1
 for(int ix=0;ix<6;ix++){
  double f=P.beta*P.E[ix]*(ix<3?norm2(A):g);
  if(initial)prior.f[ix][k]=.5*d2*f;
  else{
   const double*u=mean.f[ix];double ell=0.,v=u[k];
   #pragma unroll
   for(int t=0;t<4;t++){
    #pragma unroll
    for(int ax=0;ax<3;ax++)ell+=weight(t)*(u[neighbor(k,x,y,w,ax,step(t))]-v);
   }
   prior.f[ix][k]=2*v-prior.f[ix][k]+d2*(P.alpha*(P.W*ell-P.nu[ix%3]*v)+f);
  }
 }
}
__device__ double inner(Z a,Z b){return a.x*b.x+a.y*b.y;}
__device__ Z gradx(const Z*u,int k,int x){
 return (DENS/(12.*STRETCH))*(8.*(u[k+fold(x+1)-x]-u[k+fold(x-1)-x])-(u[k+fold(x+2)-x]-u[k+fold(x-2)-x]));
}
template<bool initial,bool odd=false>
__global__ void detector(const Z*g,Z*prev,double omega){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 if(odd&&(x==0||x==H)){prev[k]={};return;}
 Z A=g[k],l={};
 #pragma unroll
 for(int t=0;t<4;t++){
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int xx=x+step(t);double sign=odd&&ax==0&&(xx<0||xx>H)?-1.:1.;
   l=l+weight(t)*(sign*g[neighbor(k,x,y,w,ax,step(t))]-A);
  }
 }
 double z=P.gauge;Z a=grad(g,k,w);
 l=l+(2*z)*Z{-a.y,a.x}-(z*z)*A;
 Z Y=gy(g,k,y);double t=P.gaugeY;
 l=l+(2*t)*Z{-Y.y,Y.x}-(t*t)*A;
 Z F=P.alpha*(P.W*l-P.m2*A);
 if(initial)prev[k]=A+dt*omega*Z{A.y,-A.x}+.5*d2*F;
 else prev[k]=2.*A-prev[k]+d2*F;
}
__global__ void endpoint(const Z*g,Z*adj,Z*prev,double*i,double*s){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 Z p=gradx(g,k,k%M);adj[k]=dt*p;prev[k]={};i[k]=0.;s[k]=-2*cross(g[k],p);
}
__global__ void density(const Z*g,const Z*h,double*i,double*s,double mult){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double a=0.;
 #pragma unroll
 for(int t=0;t<4;t++){
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(k,x,y,w,ax,step(t)),xx=x+step(t);
   double sign=ax==0&&(xx<0||xx>H)?-1.:1.;
   a+=weight(t)*cross(g[k]-g[j],h[k]-sign*h[j]);
  }
 }
 if(x==0||x==H){i[k]=s[k]=0.;return;}
 double z=P.gauge;
 a+=2*z*z*cross(g[k],h[k])+2*z*(inner(grad(g,k,w),h[k])-inner(g[k],grad(h,k,w)));
 double t=P.gaugeY;
 a+=2*t*t*cross(g[k],h[k])+2*t*(inner(gy(g,k,y),h[k])-inner(g[k],gy(h,k,y)));
 double f=2*P.beta*dt*mult;
 i[k]=f*cross(g[k],h[k]);s[k]=f*P.W*a;
}
__device__ double warpSum(double x){
 for(int i=16;i;i/=2)x+=__shfl_down_sync(0xffffffff,x,i);
 return x;
}
__global__ void measure(Means m,const double*i,const double*s,double*partial,int center,int offset,int side){
 int k=blockIdx.x*BS+threadIdx.x;double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  int base=M*(wrap(y-side)+n*wrap(w-offset));
  int p=cent(wrap(x-center)),q=cent(wrap(-x-center));
  double fp=p<0?-1.:1.,fq=q<0?-1.:1.;
  double ti=fp*i[base+abs(p)]+fq*i[base+abs(q)];
  double ts=fp*s[base+abs(p)]+fq*s[base+abs(q)];
  double f=(x&&x<H?1.:.5);
  #pragma unroll
  for(int c=0;c<6;c++){
   double v=m.f[c][k]*f;d[c]=v*ti;d[c+6]=v*ts;
  }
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
 Params pars;double phase,omega,det;
 if(scanf("%lf%lf%lf%lf%lf%lf%lf%lf",&phase,&omega,&det,&pars.alpha,&pars.beta,&pars.W,&pars.m1,&pars.m2)!=8)return 1;
 if(scanf("%lf",&pars.carrier)!=1)return 1;
 double sidecarrier;int sideoffset;
 if(scanf("%lf%lf%d",&pars.gaugeY,&sidecarrier,&sideoffset)!=3)return 1;
 double amp,width,probe,mode;int offset,locations[2];
 if(scanf("%lf%lf%lf%lf%lf%d%d%d",&pars.gauge,&amp,&width,&probe,&mode,&offset,&locations[0],&locations[1])!=8)return 1;
 for(double&x:pars.nu)if(scanf("%lf",&x)!=1)return 1;
 for(double&x:pars.E)if(scanf("%lf",&x)!=1)return 1;
 OK(cudaMemcpyToSymbol(P,&pars,sizeof(pars)));
 auto zs=[](){return (Z*)alloc(2ULL*V);};
 Z*q=zs(),*old=zs(),*g=zs(),*prev=zs(),*h=zs(),*last=zs();
 Means m,prior;
 for(int a=0;a<6;a++){m.f[a]=alloc(V);prior.f[a]=alloc(V);OK(cudaMemset(m.f[a],0,8ULL*V));}
 double*i=alloc(V),*s=alloc(V),*partial=alloc(NC*NB),*output=alloc((readsteps+1)*2*NC);
 init<<<NB,BS>>>(q,width,amp,phase,0.);
 init<<<NB,BS>>>(g,probe,.01,mode,sidecarrier);
 for(int j=0;j<endstep;j++){
  if(j)source<false><<<NB,BS>>>(q,old,m,prior,omega);
  else source<true><<<NB,BS>>>(q,old,m,prior,omega);
  swap(q,old);swap(m,prior);
  if(j<readsteps){
   if(j)detector<false><<<NB,BS>>>(g,prev,det);
   else detector<true><<<NB,BS>>>(g,prev,det);
   swap(g,prev);
  }
 }

 for(int j=readsteps;j>=0;j--){
  if(j==readsteps)endpoint<<<NB,BS>>>(g,h,last,i,s);
  else density<<<NB,BS>>>(g,h,i,s,j==0?.5:1.);
  for(int z=0;z<2;z++){
   measure<<<NB,BS>>>(m,i,s,partial,locations[z]*DENS,offset,sideoffset);
   reduce<<<NC,BS>>>(partial,output+(j*2+z)*NC);
  }
  if(j==0)break;
  if(j!=readsteps){
   source<false><<<NB,BS>>>(q,old,m,prior,omega);
   detector<false><<<NB,BS>>>(g,prev,det);
   detector<false,true><<<NB,BS>>>(h,last,det);
   swap(h,last);
  }
  swap(q,old);swap(m,prior);swap(g,prev);
 }
 vector<double> out((readsteps+1)*2*NC);
 OK(cudaMemcpy(out.data(),output,out.size()*8,cudaMemcpyDeviceToHost));
 for(double x:out)if(!isfinite(x))return 4;
 fwrite(out.data(),8,out.size(),stdout);
}
