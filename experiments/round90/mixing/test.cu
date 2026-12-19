#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr double pi=3.14159265358979323846,h=.19671567867310397,A=84.7944954564049;
constexpr int n=400,m=201,D=n*n*5,K=m*D;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__constant__ double C[50],S[50];
__global__ void seed(double*u,double*p,int b,int ppm){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n,z=i%5;
 p[i]=((x+y+w)%2?-A:A)*(1.+ppm*1.e-6);
 u[i]=p[i]+(b<0?0:.01*C[10*((z+2000-b*y)%5)]);
}
__global__ void addA(double*u,int a){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n;
 u[i]+=.01*C[2*((5*a*x+y)%25)]*((x+y+w)%2?-1:1);
}
__device__ int wrap(int a){return (a+n)%n;}
__device__ int reflect(int a){return a<0?-a:a>=m?n-a:a;}
__global__ void step(const double*u,double*p,const double*drive,double scale,int law,int*flag){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n,z=i%5;
 double s=u[i],d=0;
 for(int r=-1;r<=1;r+=2){
  d+=.25*(u[i+5*n*(wrap(x+r)-x)]-s);
  d+=.25*(u[i+5*(wrap(y+r)-y)+(z+400+r*x)%5-z]-s);
  d+=.25*(u[i+D*(reflect(w+r)-w)]-s);
  d+=u[i+5*n*(wrap(x+5*r)-x)]-s;
  d+=u[i+5*(wrap(y+5*r)-y)]-s;
  d+=u[i+D*(reflect(w+5*r)-w)]-s;
 }
 double a=copysign(fabs(s)>60.?A:35.207678554106884,s);
 double e=s-a;
 if(fabs(e)>2)atomicExch(flag,1);
 double f=s*(.1*log(fmax(s*s,1e-100))-1);
 if(law==1&&fabs(a)<60.)f-=1.9932388495541742*.1*e*e/a;
 if(law==2||law==3)f-=.1*e*e/a;
 if(law==3)f+=e*e*e/(30*a*a);
 if(law==4)f=a*(.1*log(a*a)-1)+e*(.1*log(a*a)-.8);
 p[i]=2*s-p[i]+h*h*(d+f+scale*drive[i/5]);
}
struct Read{double re,im,v;};
__global__ void observe(const double*u,Read*out){
 int w=blockIdx.x*128+threadIdx.x;if(w>90||w<30)return;
 double re=0,im=0,v=0;
 for(int z=0;z<5;z++)v+=u[D*w+z];
 for(int j=-5;j<5;j++){
  double val=0;
  for(int x=-5;x<5;x++)for(int z=0;z<5;z++)val+=C[z*10]*u[D*w+5*(wrap(x)*n+wrap(5*j))+z];
  re+=val*C[10*((j+5)%5)];im-=val*S[10*((j+5)%5)];
 }
 out[w-30]={re/500,im/500,v/5};
}
int main(int argc,char**argv){
 double sign=1.; int law=atoi(argv[1]);int*flag;OK(cudaMalloc(&flag,sizeof(int)));
 double c[50],s[50];for(int i=0;i<50;i++){c[i]=cos(2*pi*i/50);s[i]=sin(2*pi*i/50);}
 OK(cudaMemcpyToSymbol(C,c,sizeof(c)));OK(cudaMemcpyToSymbol(S,s,sizeof(s)));
 double *u,*p,*drive;Read* out;
 for(double** a:{&u,&p})OK(cudaMalloc(a,8ULL*K));
 OK(cudaMalloc(&drive,K/5*8));OK(cudaMalloc(&out,22*61*sizeof(Read)));
 vector<double>rho(K/5);double norm=0;
 for(int i=0;i<K/5;i++){
  int w=i/(n*n),x=i/n%n,y=i%n;x=min(x,n-x);y=min(y,n-y);
  double r=.04*(x*x+y*y+w*w);
  if(r<=64){rho[i]=exp(-r/(2*1.6*1.6));norm+=.008*rho[i]*(w?2:1);}
 }
 for(auto &x:rho)x/=norm;
 OK(cudaMemcpy(drive,rho.data(),K/5*8,cudaMemcpyHostToDevice));
 vector<Read> obs(22*61);
 for(int ppm:{0,-1000,1000})for(int a=-1;a<5;a++)for(int b=-1;b<5;b++){
  OK(cudaMemset(flag,0,sizeof(int)));seed<<<(K+255)/256,256>>>(u,p,b,ppm);
  for(int t=0;t<22;t++){
   if(t==2&&a>=0)addA<<<(K+255)/256,256>>>(u,a);
   step<<<(K+255)/256,256>>>(u,p,drive,sign*(t>=32?1:.5-.5*cos(pi*t/32)),law,flag);swap(p,u);
   observe<<<1,128>>>(u,out+t*61);
  }
  OK(cudaMemcpy(obs.data(),out,22*61*sizeof(Read),cudaMemcpyDeviceToHost));
  int check;OK(cudaMemcpy(&check,flag,sizeof(int),cudaMemcpyDeviceToHost));
  fprintf(stderr,"run %d %d %d %d %d\n",law,ppm,a,b,check);
  fwrite(obs.data(),sizeof(Read),obs.size(),stdout);fflush(stdout);
 }
}
