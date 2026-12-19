#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr double pi=3.14159265358979323846,h=.2,A=84.79318771573914;
constexpr int n=500,m=251,D=n*n*5,K=m*D;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__constant__ double C[50],S[50];
__global__ void seed(double*u,double*p,int b){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n,z=i%5;
 p[i]=((x+y+w)%2?-A:A);
 u[i]=p[i]+(b<0?0:.01*C[10*((z+2000-b*y)%5)]);
}
__global__ void addA(double*u,int a){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n;
 u[i]+=.01*C[2*((5*a*x+y)%25)]*((x+y+w)%2?-1:1);
}
__device__ int wrap(int a){return (a+n)%n;}
__device__ int reflect(int a){return a<0?-a:a>=m?n-a:a;}
__global__ void step(const double*u,double*p,const double*drive,double scale,int q){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n,z=i%5;
 double s=u[i],d=0;
 for(int r=-1;r<=1;r+=2){
  d+=.20890894205034952*(u[i+5*n*(wrap(x+r)-x)]-s);
  d+=.20890894205034952*(u[i+5*(wrap(y+r)-y)+(z+2500+r*q*x)%5-z]-s);
  d+=.20890894205034952*(u[i+D*(reflect(w+r)-w)]-s);
  d+=u[i+5*n*(wrap(x+5*r)-x)]-s;
  d+=u[i+5*(wrap(y+5*r)-y)]-s;
  d+=u[i+D*(reflect(w+5*r)-w)]-s;
 }
 p[i]=2*s-p[i]+h*h*(d+s*(.1*log(fmax(s*s,1e-100))-1)+scale*drive[i/5]);
}
struct Read{double re,im,v,var,vel,edges,feed;};
__device__ double f(double x){return x*(.1*log(fmax(x*x,1e-100))-1);}
__device__ double mean5(const double*u){double s=0;for(int z=0;z<5;z++)s+=u[z];return s/5;}
__global__ void observe(const double*u,const double*p,Read*out){
 int w=blockIdx.x*128+threadIdx.x;if(w>90||w<30)return;
 double re=0,im=0,v=0;
 for(int z=0;z<5;z++)v+=u[D*w+z];
 for(int j=-5;j<5;j++){
  double val=0;
  for(int x=-5;x<5;x++)for(int z=0;z<5;z++)val+=C[z*10]*u[D*w+5*(wrap(x+5)*n+wrap(5*j))+z];
  re+=val*C[10*((j+5)%5)];im-=val*S[10*((j+5)%5)];
 }
 double vm=v/5,pm=mean5(p+w*D),var=0,vel=0,edges=0,feed=0;
 for(int z=0;z<5;z++){
   double x=u[w*D+z],dx=x-vm,dv=(dx-(p[w*D+z]-pm))/.2;
   var+=dx*dx;vel+=dv*dv;feed+=f(x);
   for(int axis=0;axis<3;axis++)for(int j=-1;j<=1;j+=2)for(int l=1;l<=5;l+=4){
      int site=axis==0?D*w+5*n*wrap(j*l):axis==1?D*w+5*wrap(j*l):D*(w+j*l);
      double d=(u[site+z]-mean5(u+site))-dx;
      edges+=.5*(l==1?.20890894205034952:1.)*d*d;
   }
 }
 out[w-30]={re/500,im/500,vm,var/5,vel/5,edges/5,feed/5-f(vm)};
}
int main(int argc,char**argv){
 int q=atoi(argv[2]); double sign=2*atof(argv[1]);
 double c[50],s[50];for(int i=0;i<50;i++){c[i]=cos(2*pi*i/50);s[i]=sin(2*pi*i/50);}
 OK(cudaMemcpyToSymbol(C,c,sizeof(c)));OK(cudaMemcpyToSymbol(S,s,sizeof(s)));
 double *u,*p,*drive;Read* out;
 for(double** a:{&u,&p})OK(cudaMalloc(a,8ULL*K));
 OK(cudaMalloc(&drive,K/5*8));OK(cudaMalloc(&out,256*61*sizeof(Read)));
 vector<double>rho(K/5);double norm=0;
 for(int i=0;i<K/5;i++){
  int w=i/(n*n),x=i/n%n,y=i%n;x=min(x,n-x);y=min(y,n-y);
  double r=.04*(x*x+y*y+w*w);
  if(r<=64){rho[i]=exp(-r/(2*1.6*1.6));norm+=.008*rho[i]*(w?2:1);}
 }
 for(auto &x:rho)x/=norm;
 OK(cudaMemcpy(drive,rho.data(),K/5*8,cudaMemcpyHostToDevice));
 vector<Read> obs(256*61);
 for(int a=-1;a<5;a++)for(int b=-1;b<5;b++){
  seed<<<(K+255)/256,256>>>(u,p,b);
  for(int t=0;t<256;t++){
   if(t==2&&a>=0)addA<<<(K+255)/256,256>>>(u,a);
   step<<<(K+255)/256,256>>>(u,p,drive,sign*(t>=32?1:.5-.5*cos(pi*t/32)),q);swap(p,u);
   observe<<<1,128>>>(u,p,out+t*61);
  }
  OK(cudaMemcpy(obs.data(),out,256*61*sizeof(Read),cudaMemcpyDeviceToHost));
  fwrite(obs.data(),sizeof(Read),obs.size(),stdout);fflush(stdout);
 }
}
