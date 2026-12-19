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
__device__ __constant__ double speed2[250];
__global__ void drift(double*x,const double*p,int L,double d){
 int i=blockDim.x*blockIdx.x+threadIdx.x;
 if(i>=125&&i<L-125){i+=blockIdx.y*L;x[i]+=d*p[i];}
}
__global__ void kick(const double*x,double*p,int L,double h,double d,int ell,int full){
 int i=blockDim.x*blockIdx.x+threadIdx.x;if(i<125||i>=L-125)return;
 int j=i%125,k=i-j,b=blockIdx.y*L;
 double r=h*(i/125),u=x[i+b],X=1+u/r;
 double acc=speed2[125*blockIdx.y+j]*(x[i+b-125]+x[i+b+125]-2*u)/(h*h);
 double a=0;
 int js[]={j,nx[j],px[j],ny[j],py[j]};
 for(int t=0;t<5;t++){
  double v=x[b+k+js[t]];
  a+=(t?1.:-4.)*v*(2+v/r);
 }
 p[i+b]+=d*(acc+X*a/16);
}
int main(int argc,char**argv){
 double s=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]),W=16*s,A=.08/(s*s);
 int ell=atoi(argv[4]),full=atoi(argv[5]),T=lround(768*s*s),n=ceil((sqrt(1.12)*T+86*s)/h),L=125*(n+1);
 int BATCH=2;
 double stiffness[250];
 for(int j=0;j<125;j++){
  stiffness[j]=.72+.1*(atoi(argv[6])%5);stiffness[j+125]=.72+.1*(j%5);
 }
 mt19937_64 gen(129000+atoi(argv[6]));
 shuffle(stiffness+125,stiffness+250,gen);
 CK(cudaMemcpyToSymbol(speed2,stiffness,sizeof(stiffness)));
 if(fwrite(stiffness,sizeof(double),250,stdout)!=250)return 3;
 vector<double>x(BATCH*L),p(BATCH*L);
 mt19937_64 rng(atoi(argv[6]));normal_distribution<double> normal;
 double dis[4][125],vel[4][125];
 for(int c=0;c<4;c++)for(int j=0;j<125;j++){dis[c][j]=normal(rng);vel[c][j]=.4*normal(rng);}
 for(int c=0;c<4;c++)for(int j=0;j<25;j++){
  double a=0,b=0;
  for(int y=0;y<5;y++){a+=dis[c][25*y+j];b+=vel[c][25*y+j];}
  for(int y=0;y<5;y++){dis[c][25*y+j]-=a/5;vel[c][25*y+j]-=b/5;}
 }
 for(int i=1;i<=n;i++){
  double r=i*h,F=A*exp(-.5*r*r/(W*W)),G=r*F*pow(r/W,ell);
  double phi=-.5*(m0*m0+m1*m1)*A*A*sqrt(M_PI)*W*W*W*erf(r/W)/(4*B*r);
  for(int j=0;j<125;j++){
   int z=i*125+j;
   x[z]=r*(phi+F*(r0[j%25]+r1[j%25]));p[z]=r*F*(m0*i0[j%25]+m1*i1[j%25]);
   
   for(int c=BATCH-1;c>=0;c--){
    double eps=c<2?.01:0.;
    x[z+c*L]=x[z]+eps*G*dis[0][j];
    p[z+c*L]=p[z]+eps*G*vel[0][j];
   }
  }
 }
 double *a,*v;size_t bytes=x.size()*sizeof(double);
 CK(cudaMalloc(&a,bytes));CK(cudaMalloc(&v,bytes));CK(cudaMemcpy(a,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(v,p.data(),bytes,cudaMemcpyHostToDevice));
 dim3 grid((L+127)/128,BATCH);
 double f=1/(2-cbrt(2.)),g=1-2*f;
 for(int t=0;t<=lround(T/dt);t++){
  if(t%lround(.5/dt)==0){
   int radius=lround(10/h);
   for(int b=0;b<BATCH;b++){
    int offset=b*L;
    CK(cudaMemcpy(x.data()+offset,a+offset,(radius+2)*125*sizeof(double),cudaMemcpyDeviceToHost));
    double row[379]={};int count=4;
    for(int j=0;j<125;j++){
     double w[]={r0[j%25],i0[j%25],r1[j%25],i1[j%25]};
     for(int m=0;m<4;m++)row[m]+=x[offset+125+j]*w[m]/(125*h);
    }
    for(int i=radius-1;i<=radius+1;i++)for(int j=0;j<125;j++)
     row[count++]=1+x[offset+125*i+j]/(i*h);
    if(fwrite(row,sizeof(double),379,stdout)!=379)return 2;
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
