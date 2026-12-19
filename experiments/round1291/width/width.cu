#include <random>
#include <cuda_runtime.h>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include "graph.h"
using namespace std;
#define CK(call) do{auto e=(call);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
constexpr double B=.95;
__device__ __constant__ double coeff[4],spacing[4];
__global__ void drift(double*x,const double*p,int L,double d){
 int i=blockDim.x*blockIdx.x+threadIdx.x;
 if(i>=125&&i<L-125){i+=blockIdx.y*L;x[i]+=d*p[i];}
}
__global__ void kick(const double*x,double*p,int L,double h,double d,int ell,int full){
 int i=blockDim.x*blockIdx.x+threadIdx.x;if(i<125||i>=L-125)return;
 int j=i%125,k=i-j,b=blockIdx.y*L;
 h=spacing[blockIdx.y];
 double r=h*(i/125),u=x[i+b],X=1+u/r;
 double acc=coeff[blockIdx.y]*(x[i+b-125]+x[i+b+125]-2*u)/(h*h);
 double a=0;
 int js[]={j,nx[j],px[j],ny[j],py[j]};
 for(int t=0;t<5;t++){
  double v=x[b+k+js[t]];
  a+=(t?1.:-4.)*v*(2+v/r);
 }
 p[i+b]+=d*(acc+X*a/16);
}
int main(int argc,char**argv){
 double speed=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]),W=20,A=.0512,s=sqrt(speed/B);
 int ell=0,full=1,T=1200,n=ceil((sqrt(1.12)*T+125)/h),L=125*(n+1);
 double K[]={B,speed,speed,speed},H[]={h,h,h,h*s};
 CK(cudaMemcpyToSymbol(coeff,K,sizeof(K)));CK(cudaMemcpyToSymbol(spacing,H,sizeof(H)));
 vector<double>x(4*L),p(4*L);
 mt19937_64 rng(atoi(argv[4]));normal_distribution<double> normal;
 double dis[4][125],vel[4][125];
 for(int c=0;c<4;c++)for(int j=0;j<125;j++){dis[c][j]=normal(rng);vel[c][j]=.4*normal(rng);}
 for(int c=0;c<4;c++)for(int j=0;j<25;j++){
  double a=0,b=0;
  for(int y=0;y<5;y++){a+=dis[c][25*y+j];b+=vel[c][25*y+j];}
  for(int y=0;y<5;y++){dis[c][25*y+j]-=a/5;vel[c][25*y+j]-=b/5;}
 }
 for(int b=0;b<4;b++)for(int i=1;i<=n;i++){
  double r=i*H[b],rho=b==2?r/s:i*h;
  double F=A*exp(-.5*rho*rho/(W*W));
  double phi=-.5*(m0*m0+m1*m1)*A*A*sqrt(M_PI)*W*W*W*erf(rho/W)/(4*B*rho);
  for(int j=0;j<125;j++){
   int z=b*L+i*125+j;
   x[z]=r*(phi+F*(r0[j%25]+r1[j%25]))+.01*r*F*dis[0][j];
   p[z]=r*F*(m0*i0[j%25]+m1*i1[j%25])+.01*r*F*vel[0][j];
  }
 }
 double *a,*v;size_t bytes=x.size()*sizeof(double);
 CK(cudaMalloc(&a,bytes));CK(cudaMalloc(&v,bytes));CK(cudaMemcpy(a,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(v,p.data(),bytes,cudaMemcpyHostToDevice));
 dim3 grid((L+127)/128,4);
 double f=1/(2-cbrt(2.)),g=1-2*f;
 for(int t=0;t<=lround(T/dt);t++){
  if(t%lround(.5/dt)==0){
   for(int b=0;b<4;b++){
    int offset=b*L+125;
    CK(cudaMemcpy(x.data()+offset,a+offset,125*sizeof(double),cudaMemcpyDeviceToHost));
    double row[4]={};
    for(int j=0;j<125;j++){
     double w[]={r0[j%25],i0[j%25],r1[j%25],i1[j%25]};
     for(int m=0;m<4;m++)row[m]+=x[offset+j]*w[m]/(125*H[b]);
    }
    if(fwrite(row,sizeof(double),4,stdout)!=4)return 2;
   }
  }
  if(t==lround(T/dt))break;
  drift<<<grid,128>>>(a,v,L,.5*f*dt);
  kick<<<grid,128>>>(a,v,L,h,f*dt,ell,full);
  drift<<<grid,128>>>(a,v,L,.5*(f+g)*dt);
  kick<<<grid,128>>>(a,v,L,h,g*dt,ell,full);
  drift<<<grid,128>>>(a,v,L,.5*(f+g)*dt);
  kick<<<grid,128>>>(a,v,L,h,f*dt,ell,full);
  drift<<<grid,128>>>(a,v,L,.5*f*dt);
 }
}
