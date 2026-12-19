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
__global__ void seed(double*u,double*p,int b,double amp){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n,z=i%5;
 p[i]=((x+y+w)%2?-A:A);
 u[i]=p[i]+(b<0?0:amp*.01*C[10*((z+2000-b*y)%5)]);
}
__global__ void addA(double*u,int a,double amp){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n;
 u[i]+=amp*.01*C[2*((5*a*x+y)%25)]*((x+y+w)%2?-1:1);
}
__device__ int wrap(int a){return (a+n)%n;}
__device__ int reflect(int a){return a<0?-a:a>=m?n-a:a;}
__device__ double force(double x){return x*(.1*log(fmax(x*x,1e-100))-1);}
__global__ void paired(const double*u,double*p,const double*d,double*v,const double*drive,double scale,int q,int*guard){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n,z=i%5;
 double s=u[i],a=d[i],lu=0,ld=0;
 for(int r=-1;r<=1;r+=2){
  int inds[6]={5*n*(wrap(x+r)-x),5*(wrap(y+r)-y)+(z+2500+r*q*x)%5-z,D*(reflect(w+r)-w),
               5*n*(wrap(x+5*r)-x),5*(wrap(y+5*r)-y),D*(reflect(w+5*r)-w)};
  for(int j=0;j<6;j++){
    double k=j<3?.20890894205034952:1.;
    lu+=k*(u[i+inds[j]]-s);ld+=k*(d[i+inds[j]]-a);
  }
 }
 double F,G;
 if(fabs(s)>1e-48&&fabs(a)<=.5*fabs(s)){
    double r=a/s,H=.1*(log(s*s)+log1p(-r*r))-1,L=.1*log1p(2*r/(1-r));
    F=s*H+a*L;G=a*H+s*L;
 }else{
    atomicExch(guard,1);
    F=.5*(force(s+a)+force(s-a));G=.5*(force(s+a)-force(s-a));
 }
 p[i]=2*s-p[i]+h*h*(lu+F);
 v[i]=2*a-v[i]+h*h*(ld+G+scale*drive[i/5]);
}
__constant__ int ringX[37]={0,5,4,3,0,-3,-4,-5,-4,-3,0,3,4,10,8,6,0,-6,-8,-10,-8,-6,0,6,8,15,12,9,0,-9,-12,-15,-12,-9,0,9,12};
__constant__ int ringY[37]={0,0,3,4,5,4,3,0,-3,-4,-5,-4,-3,0,6,8,10,8,6,0,-6,-8,-10,-8,-6,0,9,12,15,12,9,0,-9,-12,-15,-12,-9};

__global__ void measure(const double*d,double*out){
 int j=threadIdx.x;if(j>60)return;
 int a=blockIdx.x,x=(ringX[a]+500)%500,y=(ringY[a]+500)%500;
 int site=D*(j+30)+5*(500*x+y);
 double val=0;for(int z=0;z<5;z++)val+=d[site+z];
 out[a*61+j]+=val/10;
}
int main(int argc,char**argv){
 int q=atoi(argv[1]),wide=atoi(argv[4]);
 double Acoef=atof(argv[2]),Bcoef=atof(argv[3]);
 double c[50],s[50];for(int i=0;i<50;i++){c[i]=cos(2*pi*i/50);s[i]=sin(2*pi*i/50);}
 OK(cudaMemcpyToSymbol(C,c,sizeof(c)));OK(cudaMemcpyToSymbol(S,s,sizeof(s)));
 double *u,*p,*d,*v,*drive;double* out;
 for(double** a:{&u,&p,&d,&v})OK(cudaMalloc(a,8ULL*K));
 OK(cudaMalloc(&drive,K/5*8));OK(cudaMalloc(&out,37*61*sizeof(double)));
 vector<double>rho(K/5);double norm=0;
 for(int i=0;i<K/5;i++){
  int w=i/(n*n),x=i/n%n,y=i%n;x=min(x,n-x);y=min(y,n-y);
  double r=.04*(x*x+y*y+w*w);
  if(r<=64){rho[i]=exp(-r/(2*1.6*1.6));norm+=.008*rho[i]*(w?2:1);}
 }
 for(auto &x:rho)x/=norm;
 OK(cudaMemcpy(drive,rho.data(),K/5*8,cudaMemcpyHostToDevice));
 vector<double> obs(37*61);

 int *guard;OK(cudaMalloc(&guard,sizeof(int)));OK(cudaMemset(guard,0,sizeof(int)));
 for(int a:{-1,1,2,4})for(int b:{-1,1,2,4}){
  OK(cudaMemset(out,0,37*61*8));
  if(!wide&&(!a||!b))continue;
  seed<<<(K+255)/256,256>>>(u,p,b,Bcoef);
  OK(cudaMemset(d,0,8ULL*K));OK(cudaMemset(v,0,8ULL*K));
  for(int t=0;t<256;t++){
   if(t==2&&a>=0)addA<<<(K+255)/256,256>>>(u,a,Acoef);
   paired<<<(K+255)/256,256>>>(u,p,d,v,drive,2*(t>=32?1:.5-.5*cos(pi*t/32)),q,guard);swap(p,u);swap(d,v);
   if(t>=216)measure<<<37,64>>>(d,out);
  }
  OK(cudaMemcpy(obs.data(),out,37*61*sizeof(double),cudaMemcpyDeviceToHost));
  fwrite(obs.data(),sizeof(double),obs.size(),stdout);fflush(stdout);
 }
 int fail=0;OK(cudaMemcpy(&fail,guard,sizeof(int),cudaMemcpyDeviceToHost));
 fprintf(stderr,"guard %d\n",fail);if(fail)exit(7);
}
