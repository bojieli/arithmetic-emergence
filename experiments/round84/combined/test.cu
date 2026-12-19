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
__global__ void step(int m,double h,double A,double*q,double*p,double*src,double level,double b,double* out){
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
  S+=d*(j==1?.25+25*b/9:1-37*b/9);
 }
 double diagonal=0.;
 for(int dx=-5;dx<=5;dx+=10)for(int dy=-5;dy<=5;dy+=10)for(int dz=-5;dz<=5;dz+=10)
  diagonal+=q[i+shift(x,dx,m)+m*shift(y,dy,m)+m*m*shift(z,dz,m)]-u;
 S+=b*diagonal;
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
int main(int argc,char**argv){
 int m=atoi(argv[1])/2+1,L=m*m*m;
 vector<double> a(L),s(L),o(3*m*16384);double norm=0;
 for(int i=0;i<L;i++){
  int x=i%m,y=i/m%m,z=i/(m*m);double r2=.04*(x*x+y*y+z*z);
  if(r2<=64){s[i]=exp(-r2/(2*1.6*1.6));norm+=.008*s[i]*(x?2:1)*(y?2:1)*(z?2:1);}
 }
 for(double&v:s)v/=norm;
 double *p,*q,*d,*out;
 for(double** t:{&p,&q,&d})OK(cudaMalloc(t,L*8ULL));OK(cudaMalloc(&out,o.size()*8));
 OK(cudaMemcpy(d,s.data(),L*8ULL,cudaMemcpyHostToDevice));
 double* raw;OK(cudaMalloc(&raw,L*8ULL));
 for(int mode:{0}){
 double h=mode==1?.2:.19671567867310397,A=mode==1?84.79318771573914:84.7944954564049;
 for(int i=0;i<L;i++)a[i]=((i%m+i/m%m+i/(m*m))%2?-A:A);
 for(int shape:{5,1,0})for(int ramp:{8192}){

  fprintf(stderr,"run %d %d %d\n",2*(m-1),shape,ramp);
  vector<double> rho(L);double shell=0;
  for(int i=0;i<L;i++){
   int x=i%m,y=i/m%m,z=i/(m*m),r2=x*x+y*y+z*z;
   if(140*140<r2&&r2<180*180)rho[i]=pow(sin(M_PI*(sqrt(r2)-140)/40),4);

   shell+=.008*rho[i]*(x?2:1)*(y?2:1)*(z?2:1);
  }
  for(int i=0;i<L;i++)rho[i]=s[i]-rho[i]/shell;
  OK(cudaMemcpy(d,rho.data(),L*8ULL,cudaMemcpyHostToDevice));
  for(double*t:{p,q})OK(cudaMemcpy(t,a.data(),L*8ULL,cudaMemcpyHostToDevice));
  for(int n=0;n<8192+ramp;n++){
   double x=double(n)/ramp;
   double level=1.;
   if(n<ramp){
    if(shape==0)level=.5-.5*cos(M_PI*x);
    else{
     level=x;double coeff=1.;
     for(int j=1;j<=shape;j++){
      coeff*=-(shape-j+1.)/(shape+j);
      level+=coeff*sin(2*M_PI*j*x)/(M_PI*j);
     }
    }
   }
   step<<<(L+255)/256,256>>>(m,h,A,q,p,d,level,1.0004/(12+8./75),out+3*m*n);
   swap(p,q);
   if((n+1)%32==0){
    avg<<<(L+255)/256,256>>>(q,m,raw);
    auto x=thrust::device_pointer_cast(raw);
    fprintf(stderr,"mean %d %g %d %.16g\n",shape,double(ramp),n+1,thrust::reduce(x,x+L,0.)/pow(2*(m-1),3));
   }
  }
  OK(cudaMemcpy(o.data(),out,o.size()*8,cudaMemcpyDeviceToHost));
  for(int n=ramp;n<ramp+8192;n+=8)for(int j=0;j<3;j++){
   double fields[122]={};
   for(int t=0;t<8;t++)for(int i=0;i<122;i++) fields[i]+=o[(3*(n+t)+j)*m+i]/8.;
   fwrite(fields,sizeof(double),122,stdout);
  }
  fflush(stdout);
 }
 }
}
