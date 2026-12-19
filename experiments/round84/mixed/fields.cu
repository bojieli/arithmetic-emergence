#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr double pi=3.14159265358979323846,h=.2,A=84.79318771573914,K=.20890894205034952;
constexpr int n=500,m=251,N=m*n*n;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__device__ int wrap(int x){return x<0?x+n:x>=n?x-n:x;}
__device__ int reflect(int x){return x<0?-x:x>=m?n-x:x;}
struct Field{double*data;__device__ double& at(int j,int i){return data[N*j+i];}};
struct Cell{double U,fp,B[5],M[5],c[5],s[5],ramp;};
__global__ void step(Field u,Field v,const double*rho,Cell cell){
 int i=blockIdx.x*256+threadIdx.x;if(i>=N)return;
 int w=i/(n*n),x=i/n%n,y=i%n,l=x%5;
 double center[6],lap[6]={};
 for(int j=0;j<6;j++)center[j]=u.at(j,i);
 for(int r=-1;r<=1;r+=2){
  int ix=i+n*(wrap(x+r)-x),iy=i+wrap(y+r)-y,iw=i+n*n*(reflect(w+r)-w);
  int jx=i+n*(wrap(x+5*r)-x),jy=i+wrap(y+5*r)-y,jw=i+n*n*(reflect(w+5*r)-w);
  double er=u.at(1,iy),ei=u.at(2,iy);
  for(int j=0;j<6;j++){
   double yy=j==1?cell.c[l]*er-r*cell.s[l]*ei:j==2?cell.c[l]*ei+r*cell.s[l]*er:u.at(j,iy);
   double s=center[j];
   lap[j]+=K*(u.at(j,ix)-s);lap[j]+=K*(yy-s);lap[j]+=K*(u.at(j,iw)-s);
   lap[j]+=u.at(j,jx)-s;lap[j]+=u.at(j,jy)-s;lap[j]+=u.at(j,jw)-s;
  }
 }
 double D=center[0],b=cell.B[l],U=cell.U;
 double source[6]={cell.ramp*rho[i],.2*b*D/U,0.,.2*cell.M[l]*D/U,.1*b*center[1]/U,-.05*b*b*D/(U*U)};
 for(int j=0;j<6;j++){
   double s=center[j],L=(j==1||j==2)?-lap[j]-12*(1+K)*s:lap[j];
   v.at(j,i)=2*s-v.at(j,i)+h*h*(L+cell.fp*s+source[j]);
 }
}
__global__ void readout(Field u,double*dest){
 int j=threadIdx.x;if(j>60)return;
 for(int k=0;k<6;k++)dest[6*j+k]=u.at(k,(j+30)*n*n);
}
double F(double x){return x*(.1*log(x*x)-1);}
int main(){
 Field u,p;double *rho,*out;
 OK(cudaMalloc(&u.data,6ULL*N*8));OK(cudaMalloc(&p.data,6ULL*N*8));
 OK(cudaMalloc(&rho,8ULL*N));OK(cudaMalloc(&out,256*61*6*8));
 vector<double> a(N);double norm=0;
 for(int i=0;i<N;i++){
  int w=i/(n*n),x=i/n%n,y=i%n;x=min(x,n-x);y=min(y,n-y);
  double r=.04*(x*x+y*y+w*w);
  if(r<=64){a[i]=exp(-r/(2*1.6*1.6));norm+=.008*a[i]*(w?2:1);}
 }
 for(auto& x:a)x/=norm;
 OK(cudaMemcpy(rho,a.data(),8ULL*N,cudaMemcpyHostToDevice));
 for(int q:{0,1,2,4})for(int b=0;b<=2;b++){
  OK(cudaMemset(u.data,0,6ULL*N*8));OK(cudaMemset(p.data,0,6ULL*N*8));
  Cell z{};z.U=A;double last=A,prevB[5]={},prevM[5]={};
  for(int j=0;j<5;j++){
    z.B[j]=1;
    int a=(q*j-b+25)%5;
    z.c[j]=cos(2*pi*a/5);z.s[j]=sin(2*pi*a/5);
  }
  for(int t=0;t<256;t++){
    z.fp=.1*log(z.U*z.U)-.8;z.ramp=t>=32?1:.5-.5*cos(pi*t/32);
    step<<<(N+255)/256,256>>>(u,p,rho,z);swap(p,u);
    readout<<<1,64>>>(u,out+t*61*6);
    for(int j=0;j<5;j++){
       double B=z.B[j],M=z.M[j];
       double L=K*(z.B[(j+4)%5]+z.B[(j+1)%5]-2*B+2*(z.c[j]-1)*B);
       double Lm=-K*(z.M[(j+4)%5]+z.M[(j+1)%5]-2*M)-12*(1+K)*M;
       prevB[j]=2*B-prevB[j]+h*h*(L+z.fp*B);
       prevM[j]=2*M-prevM[j]+h*h*(Lm+z.fp*M+.05*B*B/z.U);
    }
    for(int j=0;j<5;j++){swap(z.B[j],prevB[j]);swap(z.M[j],prevM[j]);}
    double U=z.U;
    z.U=2*U-last+h*h*(F(U)-12*(1+K)*U);last=U;
  }
  vector<double>row(256*61*6);
  OK(cudaMemcpy(row.data(),out,row.size()*8,cudaMemcpyDeviceToHost));
  fwrite(row.data(),sizeof(double),row.size(),stdout);fflush(stdout);fprintf(stderr,"q%d b%d\n",q,b);
 }
}
