#include <cuda_runtime.h>
#include <thrust/transform_reduce.h>
#include <thrust/iterator/counting_iterator.h>
#include <thrust/execution_policy.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
constexpr int N=BOX,H=N/2,M=H+1,L=M*M*M;
__device__ int refl(int t){return t<0?-t:t>H?N-t:t;}
__device__ double lap(const double*a,int i,int x,int y,int z){
 double s=0;
 for(int j=1;j<=5;j+=4){
  double v=0;
  for(int r=-j;r<=j;r+=2*j){
   int t=x+r;
   v+=a[i-x+refl(t)]-a[i];
   v+=a[i+M*(refl(y+r)-y)]-a[i];
   v+=a[i+M*M*(refl(z+r)-z)]-a[i];
  }
  s+=v*(j==1?.25:1.);
 }
 return s;
}
__global__ void step(double hh,const double*v,double*prev,const double*b,double*old,const double*src,double level,double c,double g){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=L)return;
 int x=i%M,y=i/M%M,z=i/(M*M);
 prev[i]=2*v[i]-prev[i]+hh*(lap(v,i,x,y,z)+c*v[i]+level*src[i]);
 old[i]=2*b[i]-old[i]+hh*(-lap(b,i,x,y,z)+(c-15)*b[i]+g*v[i]*v[i]);
}
struct Moment{
 double *v,*b;
 __device__ double3 operator()(int i)const{
  int x=i%M,y=i/M%M,z=i/(M*M);
  int w=(x&&x<H?2:1)*(y&&y<H?2:1)*(z&&z<H?2:1);
  return make_double3(w*v[i]*b[i],w*v[i]*v[i]*v[i],w*b[i]*(((x+y+z)&1)?-1:1));
 }
};
struct Add{
 __host__ __device__ double3 operator()(double3 p,double3 q)const{return make_double3(p.x+q.x,p.y+q.y,p.z+q.z);}
};
int main(){
 double *v,*b,*prev,*old,*src;
 for(double **p:{&v,&b,&prev,&old,&src})OK(cudaMalloc(p,L*8ULL));
 for(int ppm:{-1000,0,1000}){
  vector<double>s(L),t(L);double norm=0,bnorm=0;
  for(int i=0;i<L;i++){
   int x=i%M,y=i/M%M,z=i/(M*M),d=x*x+y*y+z*z;
   double r2=.04*d;
   if(r2<=64){s[i]=exp(-r2/(2*1.6*1.6));norm+=.008*s[i]*(x?2:1)*(y?2:1)*(z?2:1);}
   if(140*140<d&&d<180*180)t[i]=pow(sin(M_PI*(sqrt(d)-140)/40),4);
   bnorm+=.008*t[i]*(x?2:1)*(y?2:1)*(z?2:1);
  }
  for(int i=0;i<L;i++)s[i]=s[i]/norm-t[i]/bnorm;
  OK(cudaMemcpy(src,s.data(),L*8ULL,cudaMemcpyHostToDevice));
  for(double*p:{v,b,prev,old})OK(cudaMemset(p,0,L*8ULL));
  double h=.19671567867310397,u=84.7944954564049*(1.+1.e-6*ppm),up=u;
  for(int n=0;n<20001;n++){
   auto i=thrust::counting_iterator<int>(0);
   auto m=thrust::transform_reduce(thrust::device,i,i+L,Moment{v,b},make_double3(0,0,0),Add{});
   double f=.1*log(u*u),c=f-.8,level=n>=2448?1:.5-.5*cos(M_PI*n/2448);
   printf("%d %d %.17g %.17g %.17g %.17g %.17g\n",ppm,n,u,c,m.x/(N*N*N),m.y/(N*N*N),m.z/(N*N*N));
   step<<<(L+255)/256,256>>>(h*h,v,prev,b,old,src,level,c,.1/u);
   swap(v,prev);swap(b,old);
   double un=2*u-up+h*h*u*(f-16);
   up=u;u=un;
  }
  fflush(stdout);
 }
}
