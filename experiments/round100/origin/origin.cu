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
__global__ void inputs(double*u,int N,int a,int b,double amp,double phi,double psi,double mod){
 int i=blockIdx.x*T+threadIdx.x;if(i>=N)return;
 int w=i/D,x=i/(5*M)%M,y=i/5%M,z=i%5,P=N/D,L=P/5;
 double perturb=mod*sin(tau*w/P);
 if(x%5==a&&y==12)u[i]+=amp*cos(tau*((4*w+L*z)%P)/P+phi+perturb);
 const int delta[5]={10,6,2,-2,-6};
 if(b>=0&&y==12+delta[b])u[i]+=amp*cos(tau*((3*w+2*L*z)%P)/P+psi-perturb);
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
constexpr int C=18;
__device__ double mean(const double*u,int o){
 double a=u[o];
 return a+.2*(((u[o+1]-a)+(u[o+2]-a))+((u[o+3]-a)+(u[o+4]-a)));
}
__global__ void collect(const double*u,double*buf,int P,int t){
 int j=blockIdx.x*T+threadIdx.x,B=P*M*4;if(j>=B)return;
 int w=j/(4*M),x=j/4%M;
 const int ylist[4]={7,11,13,17};int y=ylist[j%4],o=w*D+5*(x*M+y);
 int base=t==-2?0:t==2?40:1+13*(t+1);
 buf[base*B+j]=mean(u,o);
 if(t==-2||t==2)return;
 for(int a=0;a<4;a++){
   int r=a==0?1:a==1?-1:a==2?5:-5;
   buf[(base+1+3*a)*B+j]=mean(u,o+5*M*(wrap(x+r)-x));
   buf[(base+2+3*a)*B+j]=mean(u,o+5*r);
   buf[(base+3+3*a)*B+j]=mean(u,o+D*(wrap(w+r,P)-w));
 }
}
__device__ double force(double v){return v*(.1*log(fmax(v*v,1e-100))-1);}
__device__ double read(double z,double scale){return scale?nearbyint(z*scale)/scale:z;}
__device__ double res(const double*b,int B,int i,int t,double scale=0,double dk=0){
 int n=1+13*(t+1);
 double u=read(b[n*B+i],scale),a=read(b[(t==-1?0:n-13)*B+i],scale),c=read(b[(t==1?40:n+13)*B+i],scale);
 double lap=0;
 for(int k=0;k<6;k++){
  int j=n+1+(k<3?k:k+3);
  lap+=(k<3?K*(1+dk):1.)*((read(b[j*B+i],scale)-u)+(read(b[(j+3)*B+i],scale)-u));
 }
 return (c-u)+(a-u)-h*h*(lap+force(u));
}
__device__ double detector(double R,double S){
 return fabs(S)/35.20998364864988*R*(1-2.5*R/(h*h*S));
}
__global__ void signals(const double*b,int P,double*out){
 __shared__ double mem[C][T];
 int w=blockIdx.x,l=threadIdx.x,B=4*M*P;
 double v[C]={};v[C-2]=1e100;
 for(int j=l;j<4*M;j+=T){
   int i=4*M*w+j;
   double S=b[27*B+i],U=b[14*B+i],r0=res(b,B,i,0),r1=res(b,B,i,1),rm=res(b,B,i,-1),R=r1-r0;
   v[0]+=detector(R,S);
   v[1]+=detector(R-r0+rm,S);
   v[2]+=detector(r0-rm,U);
   v[3]+=b[40*B+i];
   v[4]+=detector(r1,S);
   v[5]+=fabs(S)/35.20998364864988*R;
   v[6]+=R;
   const double scale[5]={1e13,1e12,1e11,1e10,1e9};
   for(int k=0;k<5;k++)v[7+k]+=detector(res(b,B,i,1,scale[k])-res(b,B,i,0,scale[k]),read(S,scale[k]));
   const double dk[4]={1e-8,1e-6,1e-4,1e-2};
   for(int k=0;k<4;k++)v[12+k]+=detector(res(b,B,i,1,0,dk[k])-res(b,B,i,0,0,dk[k]),S);
   v[C-2]=fmin(v[C-2],fabs(S));v[C-1]=fmax(v[C-1],fabs(S));
 }
 for(int k=0;k<C;k++)mem[k][l]=v[k];
 for(int r=T/2;r;r>>=1){
   __syncthreads();
   if(l<r){
    for(int k=0;k<C-2;k++)mem[k][l]+=mem[k][l+r];
    mem[C-2][l]=fmin(mem[C-2][l],mem[C-2][l+r]);
    mem[C-1][l]=fmax(mem[C-1][l],mem[C-1][l+r]);
   }
 }
 if(!l)for(int k=0;k<C;k++)out[w*C+k]=mem[k][0];
}
int dist(int x,int y,int p){int d=(x-y+2*p)%p;return min(d,p-d);}
int main(int argc,char**argv){
 if(argc!=15||atoi(argv[1])!=M)return 2;
 int L=atoi(argv[2]),q=atoi(argv[3]),pre=atoi(argv[4]),P=5*L,N=D*P;
 double amp=atof(argv[9]),s=atof(argv[5]),slope=atof(argv[13]);
 int sx=atoi(argv[6]),sy=atoi(argv[7]),sw=atoi(argv[8]),shape=atoi(argv[14]);
 double *u,*v,*a,*b,*out,*rho,*buf;
 for(auto z:{&u,&v,&a,&b})OK(cudaMalloc(z,N*8ULL));
 OK(cudaMalloc(&out,36*C*P*8));OK(cudaMalloc(&rho,N/5*8));OK(cudaMalloc(&buf,41*P*M*4*8ULL));
 vector<double>r(N/5);double norm=0;
 for(int i=0;i<N/5;i++){
  int w=i/(M*M),x=i/M%M,y=i%M;
  for(int j=0;j<(shape==2?2:1);j++){
    double X=dist(x,sx-19*j,M),Y=dist(y,sy+7*j,M),W=dist(w,sw+23*j,P);
    if(shape==1){X*=1.5;Y*=.8;W*=1.25;}
    double r2=.04*(X*X+Y*Y+W*W);
    if(r2<=64)r[i]+=(j?.6:1.)*exp(-r2/(2*1.6*1.6));
  }
  norm+=.008*r[i];
 }
 for(double& z:r)z/=norm;
 OK(cudaMemcpy(rho,r.data(),N/5*8,cudaMemcpyHostToDevice));
 int grid=(N+T-1)/T,ap=(P*M*4+T-1)/T;
 init<<<grid,T>>>(a,b,N);
 auto advance=[&](double*&u,double*&v,int t){
   double ramp=t>=32?1.:.5-.5*cos(.5*tau*t/32);
   step<<<grid,T>>>(u,v,N,q,rho,s*ramp*(1+slope*max(-1,t-pre)));
   swap(u,v);
 };
 for(int t=0;t<pre;t++){
   if(t>=pre-2)collect<<<ap,T>>>(a,buf,P,t-pre);
   advance(a,b,t);
 }
 int cursor=0;
 for(int i=-1;i<=4;i++)for(int j=-1;j<=4;j++){
  OK(cudaMemcpy(u,a,N*8ULL,cudaMemcpyDeviceToDevice));
  OK(cudaMemcpy(v,b,N*8ULL,cudaMemcpyDeviceToDevice));
  inputs<<<grid,T>>>(u,N,i,j,amp,atof(argv[10]),atof(argv[11]),atof(argv[12]));
  for(int t=0;t<3;t++){
    collect<<<ap,T>>>(u,buf,P,t);
    if(t<2)advance(u,v,t+pre);
  }
  signals<<<P,T>>>(buf,P,out+cursor);cursor+=C*P;
 }
 vector<double> profiles(cursor);
 OK(cudaMemcpy(profiles.data(),out,cursor*8,cudaMemcpyDeviceToHost));
 fwrite(profiles.data(),sizeof(double),cursor,stdout);
}
