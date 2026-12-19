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
struct Cell{double U,fp,c[5],s[5],ramp;};
__constant__ double cw[25];
__global__ void initialize(Field u,int a,int t){
 int i=blockIdx.x*256+threadIdx.x;if(i>=N)return;
 int w=i/(n*n),x=i/n%n,y=i%n;
 if(t==0)u.at(1,i)=1.;
 else u.at(9,i)=((w+x+y)%2?-1.:1.)*cw[(5*a*x+y)%25];
}
__global__ void step(Field u,Field v,const double*rho,Cell cell){
 int i=blockIdx.x*256+threadIdx.x;if(i>=N)return;
 int w=i/(n*n),x=i/n%n,y=i%n,l=x%5;
 double s[17],F[17]={};
 #pragma unroll
 for(int j=0;j<17;j++)s[j]=u.at(j,i);
 double U=(w+x+y)%2?-cell.U:cell.U;
 double d2=.2/U,d3=-.2/(U*U),d4=.4/(U*U*U);
 double D=s[0],A0=s[9],C=s[10],G=s[11],Y=s[12],Z=s[13];
 double bb=.5*(s[1]*s[1]+s[2]*s[2]),be=.5*(s[1]*s[3]+s[2]*s[4]);
 double bx=.5*(s[1]*s[5]+s[2]*s[6]),bt=.5*(s[1]*s[7]+s[2]*s[8]),xe=.5*(s[5]*s[3]+s[6]*s[4]);
 F[0]=cell.ramp*rho[i];
 #pragma unroll
 for(int k=0;k<2;k++){
   F[3+k]=d2*D*s[1+k];
   F[5+k]=d2*A0*s[1+k];
   F[7+k]=d2*(A0*s[3+k]+D*s[5+k]+Y*s[1+k])+d3*A0*D*s[1+k];
 }
 F[10]=.5*d2*bb;
 F[11]=d2*(D*C+be)+.5*d3*D*bb;
 F[12]=d2*A0*D;
 F[13]=d2*(A0*C+bx)+.5*d3*A0*bb;
 F[14]=d2*(A0*G+D*Z+C*Y+bt+xe);
 F[15]=d3*(A0*D*C+A0*be+D*bx+.5*Y*bb);
 F[16]=.5*d4*A0*D*bb;
 #pragma unroll
 for(int j=0;j<17;j++){
   double L=0,t=s[j];
   #pragma unroll
   for(int r=-1;r<=1;r+=2){
     int iy=i+wrap(y+r)-y;
     double yy=u.at(j,iy);
     if(j>=1&&j<=8)yy=cell.c[l]*yy+(j%2?-1:1)*r*cell.s[l]*u.at(j%2?j+1:j-1,iy);
     L+=K*(u.at(j,i+n*(wrap(x+r)-x))-t);L+=K*(yy-t);L+=K*(u.at(j,i+n*n*(reflect(w+r)-w))-t);
     L+=u.at(j,i+n*(wrap(x+5*r)-x))-t;L+=u.at(j,i+wrap(y+5*r)-y)-t;L+=u.at(j,i+n*n*(reflect(w+5*r)-w))-t;
   }
   v.at(j,i)=2*t-v.at(j,i)+h*h*(L+cell.fp*t+F[j]);
 }
}
__constant__ int ringX[37]={0,5,4,3,0,-3,-4,-5,-4,-3,0,3,4,10,8,6,0,-6,-8,-10,-8,-6,0,6,8,15,12,9,0,-9,-12,-15,-12,-9,0,9,12};
__constant__ int ringY[37]={0,0,3,4,5,4,3,0,-3,-4,-5,-4,-3,0,6,8,10,8,6,0,-6,-8,-10,-8,-6,0,9,12,15,12,9,0,-9,-12,-15,-12,-9};

__global__ void readout(Field u,double*dest){
 int j=threadIdx.x;if(j>60)return;
 int a=blockIdx.x;
 int site=(j+30)*n*n+n*wrap(ringX[a])+wrap(ringY[a]);
 int p=(a*61+j)*4;
 dest[p]+=u.at(11,site);
 for(int k=0;k<3;k++)dest[p+1+k]+=u.at(14+k,site);
}
double force(double x){return x*(.1*log(x*x)-1);}
int main(){
 Field u,p;double *rho,*out;
 OK(cudaMalloc(&u.data,17ULL*N*8));OK(cudaMalloc(&p.data,17ULL*N*8));
 OK(cudaMalloc(&rho,8ULL*N));OK(cudaMalloc(&out,37*61*4*8));
 double C[25];for(int j=0;j<25;j++)C[j]=cos(2*pi*j/25);OK(cudaMemcpyToSymbol(cw,C,sizeof(C)));
 vector<double> a(N);double norm=0;
 for(int i=0;i<N;i++){
  int w=i/(n*n),x=i/n%n,y=i%n;x=min(x,n-x);y=min(y,n-y);
  double r=.04*(x*x+y*y+w*w);
  if(r<=64){a[i]=exp(-r/(2*1.6*1.6));norm+=.008*a[i]*(w?2:1);}
 }
 for(auto& x:a)x/=norm;
 OK(cudaMemcpy(rho,a.data(),8ULL*N,cudaMemcpyHostToDevice));
 for(int q:{0,1,2})for(int aa=0;aa<=2;aa++)for(int b=0;b<=2;b++){
  OK(cudaMemset(u.data,0,17ULL*N*8));OK(cudaMemset(p.data,0,17ULL*N*8));OK(cudaMemset(out,0,37*61*4*8));
  Cell z{};z.U=A;double last=A;
  for(int j=0;j<5;j++){int a=(q*j-b+25)%5;z.c[j]=cos(2*pi*a/5);z.s[j]=sin(2*pi*a/5);}
  for(int t=0;t<256;t++){
    if(t==0||t==2)initialize<<<(N+255)/256,256>>>(u,aa,t);
    z.fp=.1*log(z.U*z.U)-.8;z.ramp=t>=32?1:.5-.5*cos(pi*t/32);
    step<<<(N+255)/256,256>>>(u,p,rho,z);swap(p,u);
    if(t>=216)readout<<<37,64>>>(u,out);
    double U=z.U;z.U=2*U-last+h*h*(force(U)-12*(1+K)*U);last=U;
  }
  vector<double>row(37*61*4);
  OK(cudaMemcpy(row.data(),out,row.size()*8,cudaMemcpyDeviceToHost));
  fwrite(row.data(),sizeof(double),row.size(),stdout);fflush(stdout);fprintf(stderr,"q%d a%d b%d\n",q,aa,b);
 }
}
