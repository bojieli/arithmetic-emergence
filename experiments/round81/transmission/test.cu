#include <cuda_runtime.h>
#include <thrust/device_ptr.h>
#include <thrust/reduce.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__device__ int shift(int x,int d,int m){int t=x+d;return (t<0?-t:t>=m?2*(m-1)-t:t)-x;}
__global__ void step(int m,double h,double A,double*q,double*p,double*src,double level,double kappa,double* out){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=m*m*m)return;
 int x=i%m,y=i/m%m,z=i/(m*m);
 double u=q[i],acc=u*(.1*log(fmax(u*u,1e-100))-1);
 double S=0;
 for(int j=1;j<=5;j+=4){
  double d=0;
  for(int r=-j;r<=j;r+=2*j){
    d+=q[i+shift(x,r,m)]-u;d+=q[i+m*shift(y,r,m)]-u;d+=q[i+m*m*shift(z,r,m)]-u;
  }
  S+=d*(j==1?kappa:1.);
 }
 double f=level*src[i];
 double value=2*u-p[i]+h*h*(S+acc+f);
 p[i]=value;
 if(y==0&&z==0)out[x]=value;
 if(x==y&&z==0)out[m+x]=value;
 if(x==y&&x==z)out[2*m+x]=value;
}
// Project yz planes, keeping x available for independent cosine projections.
__global__ void partial(const double*q,int m,double*raw){
 int x=blockIdx.x*128+threadIdx.x, t=blockIdx.y*32;
 if (x>=m)return;
 double sum=0;
 for(int j=t;j<t+32&&j<m*m;j++){
  int y=j%m,z=j/m;
  sum+=(y&&y<m-1?2:1)*(z&&z<m-1?2:1)*q[m*j+x];
 }
 raw[blockIdx.y*m+x]=sum;
}
__global__ void planes(const double*raw,int m,int groups,double*out){
 int x=blockIdx.x*128+threadIdx.x;
 if(x>=m)return;
 double sum=0.;
 for(int j=0;j<groups;j++)sum+=raw[j*m+x];
 out[x]=sum/(4.*(m-1)*(m-1));
}
int main(int argc,char**argv){
 int m=atoi(argv[1])/2+1,L=m*m*m;
 vector<double> a(L),s(L),o(3*m*12288);double norm=0;
 for(int i=0;i<L;i++){
  int x=i%m,y=i/m%m,z=i/(m*m);double r2=.04*(x*x+y*y+z*z);
  if(r2<=64){s[i]=exp(-r2/(2*1.6*1.6));norm+=.008*s[i]*(x?2:1)*(y?2:1)*(z?2:1);}
 }
 for(double&v:s)v/=norm;
 double *p,*q,*d,*out;
 for(double** t:{&p,&q,&d})OK(cudaMalloc(t,L*8ULL));OK(cudaMalloc(&out,o.size()*8));
 OK(cudaMemcpy(d,s.data(),L*8ULL,cudaMemcpyHostToDevice));
 int groups=(m*m+31)/32;
 vector<double> data(513*m);
 double *raw,*project;
 OK(cudaMalloc(&raw,m*groups*8ULL)); OK(cudaMalloc(&project,data.size()*8ULL));
 for(int mode:{0}){
 double h=mode==1?.2:.19671567867310397,A=mode==1?84.79318771573914:84.7944954564049;
 for(int i=0;i<L;i++)a[i]=((i%m+i/m%m+i/(m*m))%2?-A:A);
 for(int j=2;j<=4;j++)for(int w:{0,1}){
  int ramp=atoi(argv[j]), balance=1;
  fprintf(stderr,"run %d %d %d\n",2*(m-1),w,ramp);
  vector<double> rho=s;
  for(auto&x:rho)x-=balance/pow(2*(m-1)*.2,3);
  OK(cudaMemcpy(d,rho.data(),L*8ULL,cudaMemcpyHostToDevice));
  for(double*t:{p,q})OK(cudaMemcpy(t,a.data(),L*8ULL,cudaMemcpyHostToDevice));
  for(int n=0;n<4096+ramp;n++){
   double x=double(n)/ramp; double level=n>=ramp?1:(w?x-sin(2*M_PI*x)/(2*M_PI):.5-.5*cos(M_PI*x));
   step<<<(L+255)/256,256>>>(m,h,A,q,p,d,level,mode==1?.20890894205034952:.25,out+3*m*n);
   swap(p,q);
   if(n+1>=ramp&&(n+1)%8==0){
    partial<<<dim3((m+127)/128,groups),128>>>(q,m,raw);
    planes<<<(m+127)/128,128>>>(raw,m,groups,project+m*((n+1-ramp)/8));
   }
  }
  OK(cudaMemcpy(data.data(),project,data.size()*8,cudaMemcpyDeviceToHost));
  fwrite(data.data(),sizeof(double),data.size(),stdout);
  OK(cudaMemcpy(o.data(),out,o.size()*8,cudaMemcpyDeviceToHost));
  for(int n=ramp;n<ramp+4096;n+=8)for(int j=0;j<3;j++){
   double fields[122]={};
   for(int t=0;t<8;t++)for(int i=0;i<122;i++) fields[i]+=o[(3*(n+t)+j)*m+i]/8.;
   fwrite(fields,sizeof(double),122,stdout);
  }
  fflush(stdout);
 }
 }
}
