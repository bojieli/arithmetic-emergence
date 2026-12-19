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
__constant__ double lam[160];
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
__global__ void evolve(const Z*a,Z*b,const Z*g,int K,int R,double dt,int first){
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
 Z acc=lap-f*(.5*r);
 Z next=first?z+(b[i]+acc*(.5*dt))*dt:z*2.-b[i]+acc*(dt*dt);
 if(!j)next.y=0;b[i]=next;
}
__global__ void sum(const double*u,double*tot,double*peak,int L,double dt){
 __shared__ double x[256];int j=threadIdx.x,h=blockIdx.x;double v=0;
 for(int i=j;i<L;i+=256)v+=u[L*h+i];
 x[j]=v;__syncthreads();
 for(int d=128;d;d/=2){if(j<d)x[j]+=x[j+d];__syncthreads();}
 if(!j){double t=tot[h]+dt*x[0];tot[h]=t;peak[h]=isfinite(t)&&isfinite(peak[h])?fmax(peak[h],fabs(t)):NAN;}
}
int main(int argc,char**argv){
 int N=atoi(argv[1]),K=N/2,T=atoi(argv[2]),R=T+701,seed=1,gap=atoi(argv[4]),B=24,L=R*(K+1);double dt=atof(argv[3]);double weights[]={1,1,.625,1.25,.625,1.25};int energy=1;
 double m[160]={};for(int j=1;j<=K;j++)m[j]=(5-sqrt(5.))/16*pow(sin(M_PI*j/N)/sin(M_PI/N),2);
 CK(cudaMemcpyToSymbol(lam,m,sizeof(m)));
 std::mt19937_64 rng(seed);std::normal_distribution<double> norm;
 Z noise[160]={};double power=0;for(int j=2;j<=K;j++){noise[j]={norm(rng),norm(rng)};power+=noise[j].x*noise[j].x+noise[j].y*noise[j].y;}
 std::vector<Z> x(B*L),v(B*L);double init[24]={},pk[24];

 int js[]={8,11,8,9,10,11};
 double theta[24];
 for(int h=0;h<B;h++){
  theta[h]=M_PI*((h%4)*.25+(h<8?0.:.0625));
  int mode=gap;double A=.009208151015845567*exp2(-js[h/4]);
  double weight[160]={},den=0;
  for(int k=2;k<=K;k++){
   double w=k==K-mode;
   weight[k]=w;
   den+=w*w*(noise[k].x*noise[k].x+noise[k].y*noise[k].y)*(energy?m[k]/m[1]:1.);
  }
  for(int j=1;j<=K;j++){
   double b=weights[h/4]*1e-6*weight[j]/sqrt(den);
   double re=j==1?1.:noise[j].x*b,im=j==1?0.:noise[j].y*b;
  if(j>1){double tmp=re;re=tmp*cos(theta[h])-im*sin(theta[h]);im=tmp*sin(theta[h])+im*cos(theta[h]);}
  for(int r=1;r<R-2;r++){
   int i=h*L+r*(K+1)+j;double f=A*.5*r*exp(-.5*r*r/4900.);
   x[i]={f*re,f*im};v[i]={f*im*sqrt(m[j]),-f*re*sqrt(m[j])};init[h]+=j*sqrt(m[j])*f*f*(re*re+im*im);
  }
 }
 }
 Z *a,*b,*g;double *u,*tot,*peak;size_t bytes=x.size()*sizeof(Z);
 CK(cudaMalloc(&a,bytes));CK(cudaMalloc(&b,bytes));CK(cudaMalloc(&g,bytes));CK(cudaMalloc(&u,bytes/2));CK(cudaMalloc(&tot,sizeof(pk)));CK(cudaMalloc(&peak,sizeof(pk)));
 CK(cudaMemcpy(a,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(b,v.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemset(tot,0,sizeof(pk)));CK(cudaMemset(peak,0,sizeof(pk)));
 dim3 grid((L+127)/128,B);
 int steps=lround(T/dt);
 double *trace;
 CK(cudaMalloc(&trace,sizeof(double)*B*steps));
 for(int t=0;t<=lround(T/dt);t++){
  torque<<<grid,128>>>(a,g,u,K,R);
  if(t)sum<<<B,256>>>(u,tot,peak,L,dt);
  if(t) CK(cudaMemcpyAsync(trace+(t-1)*B,tot,B*sizeof(double),cudaMemcpyDeviceToDevice));
  evolve<<<grid,128>>>(a,b,g,K,R,dt,t==0);std::swap(a,b);
 }
 std::vector<double> history(steps*B);
 CK(cudaMemcpy(history.data(),trace,steps*B*sizeof(double),cudaMemcpyDeviceToHost));
 CK(cudaMemcpy(pk,peak,sizeof(pk),cudaMemcpyDeviceToHost));


 double stats[24][4]={};
 for(int t=0;t<steps;t++){
  double y[24],M[2]={};
  for(int h=0;h<B;h++){
   y[h]=history[t*B+h]/init[h];
   if(!isfinite(y[h]))return 2;
   if(h<8)M[h/4]+=.25*y[h];
  }
  double G=(M[0]-64*M[1])/(1.-exp2(-6*gap)),F=M[0]-G;
  double C=.5*(y[0]-y[2]),S=.5*(y[1]-y[3]);
  for(int h=8;h<B;h++){
   double a=exp2(8-js[h/4]),b=weights[h/4],u=a*a*b*b*b*b,v=pow(a,2*gap+1)*b*b;
   double mean=F*u+G*a*v;
   double phase=(C*cos(2*theta[h])+S*sin(2*theta[h]))*v;
   double vals[]={y[h],y[h]-mean-phase,y[h]-mean-C*v,y[h]-64*M[1]*u-phase};
   for(int j=0;j<4;j++){
    if(!isfinite(vals[j]))return 3;
    stats[h][j]=fmax(stats[h][j],fabs(vals[j]));
   }
  }
 }
 for(int h=8;h<B;h++){
  printf("%d %.8g %d %d %.8g %d",N,dt,gap,js[h/4],weights[h/4],1+4*(h%4));
  for(double x:stats[h])printf(" %.17g",x);
  printf("\n");
 }
}
