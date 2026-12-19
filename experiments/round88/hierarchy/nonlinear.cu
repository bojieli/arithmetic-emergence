#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
constexpr int W=512,R=10,MAX=4920;
__global__ void solve(double *out){
 extern __shared__ double shared[];
 double *u=shared,*p=shared+MAX,*tmp=shared+2*MAX;
 int id=blockIdx.x,tid=threadIdx.x;
 int j=id%12,ppm=(j%6>=3)?-10000:10000,order=3;
 int t0=j<6?3670:4900,n=t0+(j%3)*10,m=j<6?1:4;
 int T=j<6?3140800:11080160;
 double eps=id<12?1e-7:id<24?1e-6:id<36?1e-5:1e-4;
 double A=84.7944954564049*(1.+ppm*1.e-6),h=.19671567867310397;
 double s[R];
 #pragma unroll
 for(int k=0;k<R;k++){
  int i=k*W+tid;s[k]=sin(2*M_PI*i*m/n);
  if(i<n)u[i]=p[i]=((i&1)?-A:A)+eps*s[k];
 }
 double maxd=0,peak=0;
 __syncthreads();
 for(int t=1;t<=T;t++){
  double acc=0;
  #pragma unroll
  for(int k=0;k<R;k++){
   int i=k*W+tid;
   if(i<n){
    double x=u[i],a=copysign(fabs(x)>60.?84.7944954564049:35.207678554106884,x),e=x-a;
    maxd=fmax(maxd,fabs(e));
    double f=.25*(u[i==0?n-1:i-1]+u[i+1<n?i+1:0])+u[i>=5?i-5:i+n-5]+u[i+5<n?i+5:i+5-n]-5*u[i==0?0:n-i]
             +x*(.1*log(x*x)-8.5)-.1*e*e/a+(order==3?e*e*e/(30*a*a):0.);
    double v=2*x-p[i]+h*h*f;
    p[i]=v;
    acc+=v*s[k];
   }
  }
  if((t&7)==0){
   for(int d=16;d;d/=2)acc+=__shfl_down_sync(0xffffffff,acc,d);
   if(tid%32==0)tmp[tid/32]=acc;
  }
  __syncthreads();
  if((t&7)==0 && tid<32){
   double v=tid<16?tmp[tid]:0.;
   for(int d=16;d;d/=2)v+=__shfl_down_sync(0xffffffff,v,d);
   if(!tid)peak=fmax(peak,fabs(v));
  }
  double*q=p;p=u;u=q;
 }
 tmp[tid]=maxd;
 __syncthreads();
 if(tid==0){
  for(int i=1;i<W;i++)maxd=fmax(maxd,tmp[i]);
  out[id*2]=peak*2/(n*eps);
  out[id*2+1]=maxd;
 }
}
int main(){
 int size=8*(2*MAX+W);double *out;OK(cudaMalloc(&out,48*2*8));
 OK(cudaFuncSetAttribute(solve,cudaFuncAttributeMaxDynamicSharedMemorySize,size));
 solve<<<48,W,size>>>(out);
 double y[96];OK(cudaMemcpy(y,out,sizeof(y),cudaMemcpyDeviceToHost));
 for(int i=0;i<48;i++)printf("%d %.17g %.17g\n",i,y[i*2],y[i*2+1]);
}
