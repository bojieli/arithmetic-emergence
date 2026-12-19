#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;
#define CHECK(cmd) do{cudaError_t err=(cmd);if(err!=cudaSuccess){fprintf(stderr,"CUDA %s\n",cudaGetErrorString(err));exit(2);}}while(0)
__global__ void step(const double *__restrict__ x,double *__restrict__ old,int nr,int nz,double dh,double dt,bool init){
 int p=blockIdx.x*blockDim.x+threadIdx.x;
 long n=(long)nr*nz,c=blockIdx.y*n+p;
 if(p>=n)return;
 int i=p/nz,j=p%nz,k=blockIdx.y;
 if(i>=nr-2||j<2||j>=nz-2){old[c]=x[c];return;}
 int a=k/5%5,z=k%5,y=k/25;
 auto fld=[&](int l){double y=x[l*n+p];return y*(2+y);};
 double v=x[c];
 double grad=(1+v)*(4*v*(2+v)-fld(y*25+(k+5)%25)-fld(y*25+(k+20)%25)-fld(((y+1)%5)*25+a*5+(z+a)%5)-fld(((y+4)%5)*25+a*5+(z+5-a)%5))*(1./16);
 auto lap=[&](const double *q){double v=q[0];
 double zz=16*(q[-1]+q[1])-30*v-q[-2]-q[2];
 double rr;
 if(i==0)rr=2*(32*q[nz]-30*v-2*q[2*nz]);
 else{
  double m=q[i==1?0:-2*nz];
  rr=16*(q[-nz]+q[nz])-30*v-q[2*nz]-m+(8*(q[nz]-q[-nz])-q[2*nz]+m)/i;
 }
 return (zz+rr)*dh;
 };
 double acc=lap(x+c)-grad;
 auto mean=[&](int yy,int xx){
  double u=0;
  for(int b=0;b<5;b++)u+=fld(yy*25+xx*5+b);
  return u*.2;
 };
 auto ring=[&](int j){
  return mean(y,(a+j)%5)+mean(y,(a+5-j)%5)+mean((y+j)%5,a)+mean((y+5-j)%5,a);
 };
 auto diag=[&](int j){
  return mean((y+j)%5,(a+j)%5)+mean((y+j)%5,(a+5-j)%5)+mean((y+5-j)%5,(a+j)%5)+mean((y+5-j)%5,(a+5-j)%5);
 };
 acc-=(1+v)*(2*(ring(1)-ring(2))-diag(1)+diag(2))*(1./40);
 old[c]=init?v+dt*(old[c]+.5*dt*acc):2*v-old[c]+dt*dt*acc;
}
int main(int argc,char**argv){
 int nr=atoi(argv[1]),nz=atoi(argv[2]),T=atoi(argv[3]);
 double h=atof(argv[4]),dt=atof(argv[5]);
 int n=nr*nz;size_t bytes=125L*n*8;
 vector<double> buf(125L*n);
 double *x,*u,*out;
 CHECK(cudaMalloc(&x,bytes));CHECK(cudaMalloc(&u,bytes));
 CHECK(cudaMalloc(&out,8L*125*nz*(T+1)));
 for(auto p:{x,u}){
  if(fread(buf.data(),1,bytes,stdin)!=bytes)return 3;
  CHECK(cudaMemcpy(p,buf.data(),bytes,cudaMemcpyHostToDevice));
 }
 int stride=lround(1/dt);
 for(int t=0;t<=T*stride;t++){
  if(t%stride==0)CHECK(cudaMemcpy2DAsync(out+125L*nz*(t/stride),8L*nz,x,8L*n,8L*nz,125,cudaMemcpyDeviceToDevice));
  step<<<dim3((n+255)/256,125),256>>>(x,u,nr,nz,1/(12*h*h),dt,t==0);
  swap(x,u);
 }
 CHECK(cudaGetLastError());
 buf.resize(125L*nz*(T+1));
 CHECK(cudaMemcpy(buf.data(),out,buf.size()*8,cudaMemcpyDeviceToHost));
 fwrite(buf.data(),8,buf.size(),stdout);
}
