#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;
#define CHECK(cmd) do{cudaError_t err=(cmd);if(err!=cudaSuccess){fprintf(stderr,"CUDA %s\n",cudaGetErrorString(err));exit(2);}}while(0)
__global__ void step(const double *__restrict__ x,double *__restrict__ old,int nr,int nz,double dh,double dt,bool init){
 int p=blockIdx.x*blockDim.x+threadIdx.x;
 int n=nr*nz,c=blockIdx.y*n+p;
 if(p>=n)return;
 int i=p/nz,j=p%nz,k=blockIdx.y;
 if(i>=nr-2||j<2||j>=nz-2){old[c]=x[c];return;}
 int a=k/5,z=k%5;
 auto fld=[&](int l){double y=x[l*n+p];return y*(2+y);};
 double v=x[c];
 double grad=(1+v)*(4*v*(2+v)-fld((k+5)%25)-fld((k+20)%25)-fld(a*5+(z+a)%5)-fld(a*5+(z+5-a)%5))*(1./16);
 const double *q=x+c;
 double zz=16*(q[-1]+q[1])-30*v-q[-2]-q[2];
 double rr;
 if(i==0)rr=2*(32*q[nz]-30*v-2*q[2*nz]);
 else{
  double m=q[i==1?0:-2*nz];
  rr=16*(q[-nz]+q[nz])-30*v-q[2*nz]-m+(8*(q[nz]-q[-nz])-q[2*nz]+m)/i;
 }
 double acc=(zz+rr)*dh-grad;
 old[c]=init?v+dt*(old[c]+.5*dt*acc):2*v-old[c]+dt*dt*acc;
}
__global__ void neutral(const double *x,double *dst,int nr,int nz,int m,int l){
 int k=blockIdx.x*blockDim.x+threadIdx.x;
 if(k>=m*(2*l+1))return;
 int i=k/(2*l+1),j=k%(2*l+1)+nz/2-l;
 double a=0;for(int c=0;c<25;c++)a+=x[(c*nr+i)*nz+j];
 dst[k]=a/25.;
}
__global__ void equator(const double* x,double* out,int nz,int offset){
 out[0]=x[offset*nz+nz/2];
}
int main(int argc,char**argv){
 int nr=atoi(argv[1]),nz=atoi(argv[2]),T=atoi(argv[3]);
 double h=atof(argv[4]),dt=atof(argv[5]);
 int n=nr*nz;size_t bytes=25L*n*8;
 vector<double> buf(25L*n);
 double *x,*u,*out;
 CHECK(cudaMalloc(&x,bytes));CHECK(cudaMalloc(&u,bytes));
 CHECK(cudaMalloc(&out,8L*25*nz*(T+1)));
 for(auto p:{x,u}){
  if(fread(buf.data(),1,bytes,stdin)!=bytes)return 3;
  CHECK(cudaMemcpy(p,buf.data(),bytes,cudaMemcpyHostToDevice));
 }
 int m=int(126/h)+1,l=int(245/h);long chunk=m*(2*l+1);
 double *shell;
 CHECK(cudaMalloc(&shell,sizeof(double)*chunk*(T-760+1)));
 double *eq;CHECK(cudaMalloc(&eq,sizeof(double)*(T+1)));
 int stride=lround(1/dt);
 for(int t=0;t<=T*stride;t++){
  if(t%stride==0)CHECK(cudaMemcpy2DAsync(out+25L*nz*(t/stride),8L*nz,x,8L*n,8L*nz,25,cudaMemcpyDeviceToDevice));
  if(t%stride==0)equator<<<1,1>>>(x,eq+t/stride,nz,lround(40/h));
  if(t%stride==0&&t/stride>=760)neutral<<<(chunk+255)/256,256>>>(x,shell+chunk*(t/stride-760),nr,nz,m,l);
  step<<<dim3((n+255)/256,25),256>>>(x,u,nr,nz,1/(12*h*h),dt,t==0);
  swap(x,u);
 }
 CHECK(cudaGetLastError());
 buf.resize(25L*nz*(T+1));
 CHECK(cudaMemcpy(buf.data(),out,buf.size()*8,cudaMemcpyDeviceToHost));
 fwrite(buf.data(),8,buf.size(),stdout);
 buf.resize(chunk*(T-760+1));
 CHECK(cudaMemcpy(buf.data(),shell,8L*buf.size(),cudaMemcpyDeviceToHost));
 fwrite(buf.data(),8,buf.size(),stdout);
 CHECK(cudaMemcpy(buf.data(),eq,8L*(T+1),cudaMemcpyDeviceToHost));
 fwrite(buf.data(),8,T+1,stdout);
}
