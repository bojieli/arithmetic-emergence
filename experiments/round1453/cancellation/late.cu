#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>
#include <random>
#include <vector>
#include <cstdlib>
using Z=double2;
#define CK(call) do{cudaError_t err=(call);if(err!=cudaSuccess){fprintf(stderr,"%d: %s\n",__LINE__,cudaGetErrorString(err));exit(1);}}while(0)
__device__ Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
__device__ Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
__device__ Z operator*(Z a,Z b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
__device__ Z operator*(Z a,double b){return {a.x*b,a.y*b};}
__device__ Z conjz(Z a){return {a.x,-a.y};}
__constant__ double lam[102];
__device__ Z get(const Z*x,int j,int K,double inv){
 if(!j)return {1.+x[0].x*inv,0};
 return (j>K?conjz(x[2*K+1-j]):x[j])*inv;
}
__global__ void torque(const Z*a,Z*g,double*u,int K,int R){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=R*(K+1))return;
 int j=i%(K+1),r=i/(K+1),n=2*K+1;
 i+=blockIdx.y*R*(K+1);
 if(!j||!r||r>=R-2){g[i]={};u[i]=0;return;}
 double inv=1./r;const Z*x=a+i-j;
 Z p={},q={};
 for(int k=j-K;k<=K;k++)p=p+get(x,k<0?k+n:k,K,inv)*get(x,j-k<0?j-k+n:j-k,K,inv);
 for(int k=K+1-j;k<=K;k++)q=q+get(x,k,K,inv)*get(x,n-j-k,K,inv);
 g[i]=(p+conjz(q))*lam[j];u[i]=-.25*n*r*r*lam[j]*(p*q).y;
}
__global__ void evolve(const Z*a,Z*b,const Z*g,int K,int R,double dt,int first,double dx){
 int i=blockIdx.x*blockDim.x+threadIdx.x,w=K+1;
 if(i>=R*w)return;
 int j=i%w,r=i/w,n=2*K+1;
 if(!r||r>=R-2)return;
 i+=blockIdx.y*R*w;
 double inv=1./r;Z f={};
 for(int k=1;k<=K;k++){
  Z l=g[i-j+k];
  f=f+l*get(a+i-j,j<k?j-k+n:j-k,K,inv)+conjz(l)*get(a+i-j,j+k,K,inv);
 }
 Z z=a[i],lap=((a[i-w]+a[i+w])*16.-z*30.-a[i+2*w]-(r==1?z*(-1.):a[i-2*w]))*(1./12);
 Z acc=lap*(1./(dx*dx))-f*(.5*r);
 Z next=first?z+(b[i]+acc*(.5*dt))*dt:z*2.-b[i]+acc*(dt*dt);
 if(!j)next.y=0;b[i]=next;
}
__global__ void sum(const double*u,double*tot,double*peak,int L,double dt){
 __shared__ double x[256],mag[256];
 int j=threadIdx.x,h=blockIdx.x;double v=0,gross=0;
 for(int i=j;i<L;i+=256){
  double term=u[L*h+i];
  v+=term;gross+=fabs(term);
 }
 x[j]=v;mag[j]=gross;__syncthreads();
 for(int d=128;d;d/=2){
  if(j<d){x[j]+=x[j+d];mag[j]+=mag[j+d];}
  __syncthreads();
 }
 if(!j){
  double t=tot[h]+dt*x[0];tot[h]=t;
  peak[h]=isfinite(t)?fmax(peak[h],fabs(t)):NAN;
  peak[4+h]+=dt*mag[0];
  peak[8+h]+=dt*fabs(x[0]);
  peak[12+h]=t;
  // The first step in a block is marked with a separate flag.
  peak[16+h]=peak[24+h]?fmin(peak[16+h],t):t;
  peak[20+h]=peak[24+h]?fmax(peak[20+h],t):t;
  peak[24+h]=1;
 }
}
int main(int argc,char**argv){
 double dx=atof(argv[4]); int group=atoi(argv[5]); const double mult[2][4]={{.99,.995,.9975,1.},{1.,1.0025,1.005,1.01}};
 int N=atoi(argv[1]),K=N/2,T=atoi(argv[2]),R=lround((T+700)/dx)+1,seed=1,B=4,L=R*(K+1);double dt=atof(argv[3]);
 double m[102]={};for(int j=1;j<=K;j++)m[j]=(5-sqrt(5.))/16*pow(sin(M_PI*j/N)/sin(M_PI/N),2);
 CK(cudaMemcpyToSymbol(lam,m,sizeof(m)));
 std::mt19937_64 rng(seed);std::normal_distribution<double> norm;
 Z noise[52]={};double power=0;for(int j=2;j<=K;j++){noise[j]={norm(rng),norm(rng)};power+=noise[j].x*noise[j].x+noise[j].y*noise[j].y;}
 std::vector<Z> x(B*L),v(B*L);double init[4]={},pk[28];
 for(int h=0;h<B;h++)for(int j=1;j<=K;j++){
  int mode=0;double A=.009208151015845567*mult[group][h],b=pow(10.,-3*(mode-1))/sqrt(power);
  double re=j==1?1.:mode<2?(mode==1&&j==K):noise[j].x*b,im=j==1||mode<2?0:noise[j].y*b;
  for(int r=1;r<R-2;r++){
   int i=h*L+r*(K+1)+j;double f=A*.5*r*exp(-.5*r*r*dx*dx/4900.);
   x[i]={f*re,f*im};v[i]={f*im*sqrt(m[j]),-f*re*sqrt(m[j])};init[h]+=j*sqrt(m[j])*f*f*(re*re+im*im);
  }
 }
 Z *a,*b,*g;double *u,*tot,*peak;size_t bytes=x.size()*sizeof(Z);
 CK(cudaMalloc(&a,bytes));CK(cudaMalloc(&b,bytes));CK(cudaMalloc(&g,bytes));CK(cudaMalloc(&u,bytes/2));CK(cudaMalloc(&tot,4*sizeof(double)));CK(cudaMalloc(&peak,sizeof(pk)));
 CK(cudaMemcpy(a,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(b,v.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemset(tot,0,4*sizeof(double)));CK(cudaMemset(peak,0,sizeof(pk)));
 dim3 grid((L+127)/128,B);
 for(int t=0;t<=lround(T/dt);t++){
  torque<<<grid,128>>>(a,g,u,K,R);
  if(t)sum<<<B,256>>>(u,tot,peak,L,dt);
  evolve<<<grid,128>>>(a,b,g,K,R,dt,t==0,dx);std::swap(a,b);
  if(t>0&&(t%lround(100/dt)==0||t==lround(T/dt))){
   CK(cudaMemcpy(pk,peak,sizeof(pk),cudaMemcpyDeviceToHost));
   for(int h=0;h<B;h++){
    printf("%d %d %.8g %d %d %d",N,int(round(t*dt)),dt,seed,group,h);
    for(int j=0;j<6;j++){
     double w=pk[4*j+h]/init[h];
     if(!isfinite(w))return 2;
     printf(" %.17g",w);
    }
    printf("\n");
   }
   fflush(stdout); CK(cudaMemset(peak,0,sizeof(pk)));
  }
 }
}
