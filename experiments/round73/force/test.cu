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

__global__ void integrate(int m,const double*q,double* a,double* b,double A,int n){
 int i=blockIdx.x*256+threadIdx.x;if(i>=151*31*31)return;
 int x=i%151,y=i/151%31,z=i/(151*31);
 double f=q[(z*m+y)*m+x];
 a[i]=(n==281?0:a[i])+f/40;b[i]=(n==281?0:b[i])+f*f/(80*A);
}
int main(int argc,char**argv){
 int m=atoi(argv[1])/2+1,L=m*m*m;
 vector<double> a(L),s(L),o(3*m*640);double norm=0;
 for(int i=0;i<L;i++){
  int x=i%m,y=i/m%m,z=i/(m*m);double r2=.04*(x*x+y*y+z*z);
  if(r2<=64){s[i]=exp(-r2/(2*1.6*1.6));norm+=.008*s[i]*(x?2:1)*(y?2:1)*(z?2:1);}
 }
 for(double&v:s)v/=norm;
 double *p,*q,*d,*out;
 for(double** t:{&p,&q,&d})OK(cudaMalloc(t,L*8ULL));OK(cudaMalloc(&out,o.size()*8));
 OK(cudaMemcpy(d,s.data(),L*8ULL,cudaMemcpyHostToDevice));
 int sz=151*31*31;double *a1,*a2;
 OK(cudaMalloc(&a1,sz*8));OK(cudaMalloc(&a2,sz*8));
 int mode=atoi(argv[2]);
 double h=mode?.2:.19671567867310397,A=mode?84.79318771573914:84.7944954564049;
 for(double sign:{1.,-1.}){
 for(int i=0;i<L;i++)a[i]=sign*((i%m+i/m%m+i/(m*m))%2?-A:A);
 for(double amp:{1.,-1.,10.,-10.}){
  for(double*t:{p,q})OK(cudaMemcpy(t,a.data(),L*8ULL,cudaMemcpyHostToDevice));
  for(int n=0;n<320;n++){
   double level=amp*(n>=32?1:.5-.5*cos(M_PI*n/32));
   step<<<(L+255)/256,256>>>(m,h,A,q,p,d,level,mode?.20890894205034952:.25,out);
   swap(p,q);
   if(n>=280)integrate<<<(sz+255)/256,256>>>(m,q,a1,a2,A,n+1);
  }
  for(double* v:{a1,a2}){
   OK(cudaMemcpy(o.data(),v,sz*8,cudaMemcpyDeviceToHost));
   fwrite(o.data(),sizeof(double),sz,stdout);fflush(stdout);
  }
 }
 }
}
