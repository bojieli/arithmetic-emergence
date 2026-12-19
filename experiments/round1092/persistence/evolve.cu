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
 int a=k/5%5,z=k%5,y=k/25;
 auto fld=[&](int l){double y=x[l*n+p];return y*(2+y);};
 double v=x[c];
 double grad=(1+v)*(4*v*(2+v)-fld(y*25+(k+5)%25)-fld(y*25+(k+20)%25)-fld(((y+1)%5)*25+a*5+(z+a)%5)-fld(((y+4)%5)*25+a*5+(z+5-a)%5))*(1./16);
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
__global__ void energy(const double *__restrict__ x,double *__restrict__ old,int nr,int nz,double dh,double dt,bool init,double* e,int nn){
 int p=blockIdx.x*blockDim.x+threadIdx.x;
 int n=nr*nz;
 if(p>=nr*nz||p>=nn*nz)return;
 int i=p/nz,j=p%nz;
 if(i>=nr-2||j<2||j>=nz-2){e[p]=0;return;}
 double total=0;
 for(int k=0;k<125;k++){
 int c=k*n+p;
 int a=k/5%5,z=k%5,y=k/25;
 auto fld=[&](int l){double y=x[l*n+p];return y*(2+y);};
 double v=x[c];
 double grad=(1+v)*(4*v*(2+v)-fld(y*25+(k+5)%25)-fld(y*25+(k+20)%25)-fld(((y+1)%5)*25+a*5+(z+a)%5)-fld(((y+4)%5)*25+a*5+(z+5-a)%5))*(1./16);
 const double *q=x+c;
 double zz=16*(q[-1]+q[1])-30*v-q[-2]-q[2];
 double rr;
 if(i==0)rr=2*(32*q[nz]-30*v-2*q[2*nz]);
 else{
  double m=q[i==1?0:-2*nz];
  rr=16*(q[-nz]+q[nz])-30*v-q[2*nz]-m+(8*(q[nz]-q[-nz])-q[2*nz]+m)/i;
 }
 double acc=(zz+rr)*dh-grad;
 double mom=init?old[c]:(v-old[c])/dt+.5*dt*acc;
 double uz=8*(q[1]-q[-1])+q[-2]-q[2];
 double ur=i?8*(q[nz]-q[-nz])+q[i==1?0:-2*nz]-q[2*nz]:0.;
 double f=v*(2+v);
 double a1=f-fld(y*25+(k+5)%25);
 double a2=f-fld(((y+1)%5)*25+a*5+(z+a)%5);
 total+=.5*(mom*mom+(uz*uz+ur*ur)*dh/12)+(a1*a1+a2*a2)/64;
 }
 e[p]=total/125;
}
int main(int argc,char**argv){
 int nr=atoi(argv[1]),nz=atoi(argv[2]),T=atoi(argv[3]);
 double h=atof(argv[4]),dt=atof(argv[5]);
 int n=nr*nz;size_t bytes=125L*n*8;
 vector<double> buf(125L*n);
 double *x,*u,*out,*e;
 int nn=1+int(ceil(64/h));
 size_t records=(size_t)nn*nz*(T/10+1);
 CHECK(cudaMalloc(&e,8L*records));
 CHECK(cudaMalloc(&x,bytes));CHECK(cudaMalloc(&u,bytes));
 CHECK(cudaMalloc(&out,8L*125*nz*(T+1)));
 for(auto p:{x,u}){
  if(fread(buf.data(),1,bytes,stdin)!=bytes)return 3;
  CHECK(cudaMemcpy(p,buf.data(),bytes,cudaMemcpyHostToDevice));
 }
 int stride=lround(1/dt);
 for(int t=0;t<=T*stride;t++){
  if(t%stride==0)CHECK(cudaMemcpy2DAsync(out+125L*nz*(t/stride),8L*nz,x,8L*n,8L*nz,125,cudaMemcpyDeviceToDevice));
  if(t%(stride*10)==0)energy<<<(nn*nz+255)/256,256>>>(x,u,nr,nz,1/(12*h*h),dt,t==0,e+(size_t)nn*nz*(t/(stride*10)),nn);
  if(t%(stride*100)==0){CHECK(cudaDeviceSynchronize());fprintf(stderr,"t %d\n",t/stride);}
  step<<<dim3((n+255)/256,125),256>>>(x,u,nr,nz,1/(12*h*h),dt,t==0);
  swap(x,u);
 }
 CHECK(cudaGetLastError());
 buf.resize(125L*nz*(T+1));
 CHECK(cudaMemcpy(buf.data(),out,buf.size()*8,cudaMemcpyDeviceToHost));
 fwrite(buf.data(),8,buf.size(),stdout);
 buf.resize(records);
 CHECK(cudaMemcpy(buf.data(),e,records*8,cudaMemcpyDeviceToHost));
 fwrite(buf.data(),8,records,stdout);
}
