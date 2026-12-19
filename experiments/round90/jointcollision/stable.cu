#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
#define OK(x) do {auto e=(x);if(e){fprintf(stderr,"CUDA %s line %d\n",cudaGetErrorString(e),__LINE__);exit(2);}}while(0)
constexpr double A=84.79318771573914,h=.2,K=.20890894205034952,tau=6.283185307179586;
constexpr int M=BOX,D=M*M*5,T=256;
__device__ int wrap(int x,int n=M){return x<0?x+n:x>=n?x-n:x;}
__global__ void init(double*u,double*v,int N){
 int i=blockIdx.x*T+threadIdx.x;if(i>=N)return;
 int w=i/D,x=i/(5*M)%M,y=i/5%M;
 u[i]=v[i]=(x+y+w)%2?-A:A;
}
__global__ void write(double*u,int N,int a,int b,double amp,int pilot){
 int i=blockIdx.x*T+threadIdx.x;if(i>=N)return;
 int w=i/D,x=i/(5*M)%M,y=i/5%M,z=i%5,P=N/D,L=P/5;
 if(x%5==a&&y==12)u[i]+=amp*cos(tau*((4*w+L*z)%P)/P);
 if(a>=0&&(M-x)%5==a&&y==M-12)u[i]+=amp*cos(tau*((4*w+L*(z+pilot))%P)/P);
 const int delta[5]={10,6,2,-2,-6};
 if(b>=0&&(y==12+delta[b]||y==M-12-delta[b]))u[i]+=amp*cos(tau*((3*w+2*L*z)%P)/P);
}
__global__ void step(const double*u,double*v,int N,int q,const double*rho,double s){
 int i=blockIdx.x*T+threadIdx.x;if(i>=N)return;
 int w=i/D,x=i/(5*M)%M,y=i/5%M,z=i%5,P=N/D;
 double g=u[i],lap=0;
 // Opposite differences added before weighting to preserve inversion symmetry.
 double sides[2][6];
 #pragma unroll
 for(int r=-1;r<=1;r+=2){
   double *t=sides[(r+1)/2];
   t[0]=u[i+(5*M)*(wrap(x+r)-x)]-g;
   t[1]=u[i+5*(wrap(y+r)-y)+(z+5000+r*q*x)%5-z]-g;
   t[2]=u[i+D*(wrap(w+r,P)-w)]-g;
   t[3]=u[i+(5*M)*(wrap(x+5*r)-x)]-g;
   t[4]=u[i+5*(wrap(y+5*r)-y)]-g;
   t[5]=u[i+D*(wrap(w+5*r,P)-w)]-g;
 }
 #pragma unroll
 for(int j=0;j<6;j++)lap+=(j<3?K:1.)*(sides[0][j]+sides[1][j]);
 v[i]=2*g-v[i]+h*h*(lap+g*(.1*log(fmax(g*g,1e-100))-1)+s*rho[i/5]);
}
__global__ void readout(const double*u,double*out){
 __shared__ double acc[3][T];
 int w=blockIdx.x,j=threadIdx.x;double a=0,b=0,c=0;
 for(int i=j;i<D/2;i+=T){
  int y=i/5%M,x=i/(5*M);
  int m=w*D+(5*M)*(x+x/5*5)+i%(5*M);
  double v=u[m]+u[m+25*M];
  a+=v;
  if(y==0||y==M/2)continue;
  int dy=abs(min(y,M-y)-12);
  double s=y<M/2?v:-v;
  b+=s;if(dy==1||dy==5)c+=s;
 }
 acc[0][j]=a;acc[1][j]=b;acc[2][j]=c;
 for(int k=T/2;k;k>>=1){
  __syncthreads();
  if(j<k)for(int d=0;d<3;d++)acc[d][j]+=acc[d][j+k];
 }
 if(!j)for(int d=0;d<3;d++)out[3*w+d]=acc[d][0]*.2;
}
__global__ void sample(const double*u,double*out){
 int w=blockIdx.x,x=threadIdx.x;
 if(x>=M)return;
 const int r[4]={-5,-1,1,5};
 for(int j=0;j<4;j++){
    int pos=D*w+5*(M*x+12+r[j]);
    out[4*(w*M+x)+j]=u[pos];
 }
}
int main(int argc,char**argv){
 int L=atoi(argv[1]),q=atoi(argv[2]),s=atoi(argv[4]),pre=atoi(argv[5]),P=5*L,N=D*P;
 double amp=atof(argv[3]);
 double *u,*v,*a,*b,*out,*rho;
 for(auto z:{&u,&v,&a,&b})OK(cudaMalloc(z,N*8ULL));
 OK(cudaMalloc(&out,36*9*P*8));OK(cudaMalloc(&rho,N/5*8));
 vector<double>r(N/5);double norm=0;
 for(int i=0;i<N/5;i++){
  int w=i/(M*M),x=i/M%M,y=(i%M+M-atoi(argv[8]))%M;
  x=min(x,M-x);y=min(y,M-y);w=min(w,P-w);
  double r2=.04*(x*x+y*y+w*w);
  if(r2<=64){r[i]=exp(-r2/(2*1.6*1.6));norm+=.008*r[i];}
 }
 for(double& z:r)z/=norm;
 OK(cudaMemcpy(rho,r.data(),N/5*8,cudaMemcpyHostToDevice));
 int grid=(N+T-1)/T;
 init<<<grid,T>>>(a,b,N);
 auto advance=[&](double*&u,double*&v,int t){
   step<<<grid,T>>>(u,v,N,q,rho,s*(t>=32?1.:.5-.5*cos(.5*tau*t/32)));
   swap(u,v);
 };
 for(int t=0;t<pre;t++)advance(a,b,t);
 int cursor=0;
 OK(cudaMemcpy(u,a,N*8ULL,cudaMemcpyDeviceToDevice));
 OK(cudaMemcpy(v,b,N*8ULL,cudaMemcpyDeviceToDevice));
 advance(u,v,pre);
 double *points; OK(cudaMalloc(&points,4*P*M*8));
 sample<<<P,512>>>(u,points);
 vector<double> forecast(4*P*M);
 OK(cudaMemcpy(forecast.data(),points,forecast.size()*8,cudaMemcpyDeviceToHost));
 fwrite(forecast.data(),sizeof(double),forecast.size(),stdout);
 for(int i=-1;i<=4;i++)for(int j=-1;j<=4;j++){
  OK(cudaMemcpy(u,a,N*8ULL,cudaMemcpyDeviceToDevice));
  OK(cudaMemcpy(v,b,N*8ULL,cudaMemcpyDeviceToDevice));
  write<<<grid,T>>>(u,N,i,j,amp,atoi(argv[7]));
  for(int t=0;t<3;t++){
    readout<<<P,T>>>(u,out+cursor);cursor+=3*P;
    if(t<2)advance(u,v,t+pre);
  }
 }
 vector<double> profiles(cursor);
 OK(cudaMemcpy(profiles.data(),out,cursor*8,cudaMemcpyDeviceToHost));
 fwrite(profiles.data(),sizeof(double),cursor,stdout);
}
