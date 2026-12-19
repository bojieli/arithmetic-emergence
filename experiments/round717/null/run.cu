#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
#ifdef __CUDACC__
#include <cuda_runtime.h>
#define CHECK(x) do{auto e=(x);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
#else
#define __constant__
#define __device__
#define __global__
#endif
constexpr int n=1401,N=n*125,B=2500,L=148;
__constant__ int idx[625];
__constant__ double wt[5],basis[B];
__device__ inline double lap(const double *v,int i,int r){
 double left=r==1?-v[i]:v[i-2],right=r+2<n?v[i+2]:v[i+2*(n-r)-3];
 return (16*(v[i-1]+(r+1<n?v[i+1]:v[i]))-left-right-30*v[i])/12;
}
__global__ void step(const double *a,double *b,double dt,bool first){
#ifdef __CUDACC__
 int c=blockIdx.y,r=blockIdx.x*blockDim.x+threadIdx.x;
 if(!r||r>=n)return;
#else
 for(int c=0;c<125;c++) for(int r=1;r<n;r++)
#endif
 {
 int i=c*n+r;double v=a[i],u=a[i+N],inv=1./r;
 double g=0,dg=0;
 for(int k=0;k<5;k++){
 int j=idx[c*5+k]*n+r;double x=a[j];
 g+=wt[k]*x*(2+x*inv);dg+=wt[k]*a[j+N]*(1+x*inv);}
 double acc=lap(a,i,r)-.5*(1+v*inv)*g;
 double da=lap(a+N,i,r)-.5*u*inv*g-(1+v*inv)*dg;
 double d=fmax(0.,(r-400)/1000.),f=.025*dt*d*d*d;
 b[i]=first?v+dt*(b[i]+.5*dt*acc):(2*v-(1-f)*b[i]+dt*dt*acc)/(1+f);
 b[i+N]=first?u+dt*(b[i+N]+.5*dt*da):(2*u-(1-f)*b[i+N]+dt*dt*da)/(1+f);
 }
}
__global__ void project(double *u){
#ifdef __CUDACC__
 int r=blockIdx.x*blockDim.x+threadIdx.x;
 if(r>=n)return;
#else
 for(int r=0;r<n;r++)
#endif
 {
  double q=0.;
  for(int i=0;i<125;i++)q+=u[r+i*n];
  q*=.008;
  for(int i=0;i<125;i++)u[r+i*n]-=q;
 }
}
__global__ void sample(const double *a,double *out,int mode){
#ifdef __CUDACC__
 int j=threadIdx.x;
 if(j>=2*L)return;
#else
 for(int j=0;j<2*L;j++)
#endif
 {
 int t=j/2,p=t-4;
 if(t>=100){mode=2;t-=96;p=t-4;}else mode=1;
 int r=t<4?1:t<52?3+5*p:(t<76?280:360)+(p-48)%4-1;
 int k=t<4?t:t<52?mode:4+(t-52)%24/4;
 const double *v=a+(t==3?0:N);
 double sum=0;
 for(int c=0;c<125;c++)sum+=v[c*n+r]*basis[k*250+2*c+j%2];
 out[j]=sum;
 }
}
int main(int argc,char **argv){
 if(argc!=5)return 3;
 double dt=atof(argv[1]);int T=atoi(argv[2]),mode=atoi(argv[3]),stride=lround(10/dt),steps=lround(T/dt);
 if(!(mode==1||mode==2)||T%10)return 4;
 vector<double>x(4*N),buf(2*L*100);
 int id[625];double w[5],v[B];
 FILE *in=fopen("basis.bin","rb"),*out=fopen(argv[4],"wb");if(!in||!out)return 5;
 if(fread(v,8,B,in)!=B||fread(id,4,625,stdin)!=625||fread(w,8,5,stdin)!=5||fread(x.data(),8,4*N,stdin)!=4*N)return 6;
 fclose(in);
 double *a,*b,*data;
#ifdef __CUDACC__
 CHECK(cudaMemcpyToSymbol(idx,id,sizeof(id)));CHECK(cudaMemcpyToSymbol(wt,w,sizeof(w)));CHECK(cudaMemcpyToSymbol(basis,v,sizeof(v)));
 CHECK(cudaMalloc(&a,16*N));CHECK(cudaMalloc(&b,16*N));CHECK(cudaMalloc(&data,buf.size()*8));
#else
 copy(id,id+625,idx);copy(w,w+5,wt);copy(v,v+B,basis);
 a=new double[2*N];b=new double[2*N];data=buf.data();
#endif
 for(int j=0;j<2;j++)for(int k=0;k<2;k++){
 double *target=(k?b:a)+j*N;
#ifdef __CUDACC__
 CHECK(cudaMemcpy(target,x.data()+(2*j+k)*N,8*N,cudaMemcpyHostToDevice));
#else
 copy_n(x.data()+(2*j+k)*N,N,target);
#endif
 }
#ifdef __CUDACC__
 project<<<(n+127)/128,128>>>(a+N);
 project<<<(n+127)/128,128>>>(b+N);
#else
 project(a+N);project(b+N);
#endif
 for(int i=0;i<steps;i++){
 if(i%stride==0){
 int slot=(i/stride)%100;
#ifdef __CUDACC__
 sample<<<1,320>>>(a,data+2*L*slot,mode);
#else
 sample(a,data+2*L*slot,mode);
#endif
 if(slot==99||i+stride>=steps){
#ifdef __CUDACC__
 CHECK(cudaMemcpy(buf.data(),data,buf.size()*8,cudaMemcpyDeviceToHost));
#endif
 for(int m=0;m<(slot+1)*2*L;m++)if(!isfinite(buf[m]))return 8;
 if(fwrite(buf.data(),2*L*8,slot+1,out)!=slot+1)return 7;
 fflush(out);
 }}
#ifdef __CUDACC__
 step<<<dim3((n+127)/128,125),128>>>(a,b,dt,!i);
 project<<<(n+127)/128,128>>>(b+N);
#else
 step(a,b,dt,!i);project(b+N);
#endif
 swap(a,b);
 }
 fclose(out);return 0;
}
