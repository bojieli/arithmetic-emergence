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
__global__ void avg(const double*q,int m,double*raw){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=m*m*m)return;
 int x=i%m,y=i/m%m,z=i/(m*m);
 raw[i]=(x&&x<m-1?2:1)*(y&&y<m-1?2:1)*(z&&z<m-1?2:1)*q[i];
}
__global__ void subtract_mean(double*q,int L,double mu){int i=blockIdx.x*256+threadIdx.x;if(i<L)q[i]-=mu;}
int main(int argc,char**argv){
 int m=atoi(argv[1])/2+1,L=m*m*m;
 vector<double> a(L),s(L),o(3*m*32768);double norm=0;
 for(int i=0;i<L;i++){
  int x=i%m,y=i/m%m,z=i/(m*m);double r2=.04*(x*x+y*y+z*z);
  if(r2<=64){s[i]=exp(-r2/(2*1.6*1.6));norm+=.008*s[i]*(x?2:1)*(y?2:1)*(z?2:1);}
 }
 for(double&v:s)v/=norm;
 double *p,*q,*d,*out;
 for(double** t:{&p,&q,&d})OK(cudaMalloc(t,L*8ULL));OK(cudaMalloc(&out,o.size()*8));
 OK(cudaMemcpy(d,s.data(),L*8ULL,cudaMemcpyHostToDevice));
 double* raw;OK(cudaMalloc(&raw,L*8ULL));
 int mode=0; for(int ppm:{-1000,0,1000}){
 double h=mode==1?.2:.19671567867310397,A=mode==1?84.79318771573914:84.7944954564049;
 for(int i=0;i<L;i++)a[i]=((i%m+i/m%m+i/(m*m))%2?-A:A)*(1.+1.e-6*ppm);
 for(int balance:{1})for(int ramp:{8*(int)round(2*(2*(m-1)*.2)/h/8)}){
  vector<double> rho=s;
  for(auto&x:rho)x-=balance/pow(2*(m-1)*.2,3);
  OK(cudaMemcpy(d,rho.data(),L*8ULL,cudaMemcpyHostToDevice));
  for(double*t:{p,q})OK(cudaMemcpy(t,a.data(),L*8ULL,cudaMemcpyHostToDevice));
  for(int n=0;n<24576+ramp;n++){
   double level=(n>=ramp?1:.5-.5*cos(M_PI*n/ramp));
   step<<<(L+255)/256,256>>>(m,h,A,q,p,d,level,mode==1?.20890894205034952:.25,out+3*m*n);
   swap(p,q);
   avg<<<(L+255)/256,256>>>(q,m,raw);
   auto x=thrust::device_pointer_cast(raw);
   double mu=thrust::reduce(x,x+L,0.)/pow(2*(m-1),3);
   subtract_mean<<<(L+255)/256,256>>>(q,L,mu);
   if((n+1)%32==0){
    avg<<<(L+255)/256,256>>>(q,m,raw);
    fprintf(stderr,"mean %d %g %d %.16g %.16g\n",ppm,double(ramp),n+1,thrust::reduce(x,x+L,0.)/pow(2*(m-1),3),mu);
   }
  }
  OK(cudaMemcpy(o.data(),out,o.size()*8,cudaMemcpyDeviceToHost));
  for(int n=ramp;n<ramp+24576;n++)for(int j:{40,50,60})for(int k:{-1,1})fwrite(o.data()+3*m*n+j+k,sizeof(double),1,stdout);fflush(stdout);
 }
 }
}
