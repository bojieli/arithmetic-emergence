#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
#include <numeric>
#include <algorithm>
using namespace std;
#define CK(x) do{cudaError_t z=(x);if(z!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(z));exit(1);}}while(0)
const int BS=256;
__device__ double reduce(double x){
    __shared__ double buf[8];
    int lane=threadIdx.x%32,warp=threadIdx.x/32;
    for(int d=16;d>0;d/=2)x+=__shfl_down_sync(0xffffffff,x,d);
    if(!lane)buf[warp]=x;
    __syncthreads();
    x=threadIdx.x<8?buf[lane]:0.;
    __syncthreads();
    if(!warp)for(int d=4;d>0;d/=2)x+=__shfl_down_sync(0xffffffff,x,d);
    return x;
}
__constant__ double cc[60],ss[60],pr[3],pi0[3];
const int D=16;
__global__ void init(double *u,double *p,const signed char *flag,int m,int N,double amp){
 int i=blockDim.x*blockIdx.x+threadIdx.x;if(i>=N)return;
 u[i]=.5+amp*flag[i];p[i]=.5;
 for(int j=0;j<3;j++){
  int a=(2*j+1)*N+i,b=a+N,w=20*j+i%20;
  double x=cc[w],y=ss[w];
  u[a]=x;u[b]=y;
  p[a]=x*pr[j]-y*pi0[j];p[b]=x*pi0[j]+y*pr[j];
 }
}
__global__ void step(const double* __restrict__ u,double* __restrict__ p,double* part,int m,int N,double ref){
 int i=blockDim.x*blockIdx.x+threadIdx.x;
 int w=i%m,z=i/m%5,y=i/(m*5)%m,x=i/(m*5*m),dx=m*5*m,dy=m*5;
 int xm=x?-dx:N-dx,xp=x==m-1?dx-N:dx;
 int ym=(y?-dy:dx-dy)+((z+m-x)%5-z)*m,yp=(y==m-1?dy-dx:dy)+((z+x)%5-z)*m;
 int wm=w?-1:m-1,wp=w==m-1?1-m:1;
 double obs[D]={};
 if(i<N){
  double lg=log(u[i]*u[i]),mass=.8-.1*lg;
  obs[0]=mass-ref;
  #pragma unroll
  for(int c=0;c<7;c++){
   int j=c*N+i;
   double b=u[j];
   double lap=(u[j+xm]-b)+(u[j+xp]-b)+(u[j+ym]-b)+(u[j+yp]-b)+(u[j+wm]-b)+(u[j+wp]-b);
   p[j]=2*b-p[j]+.04*(c?lap-mass*b:lap-b+.1*b*lg);
   if(c%2==1){
    int k=c/2,t=20*k+i%20;
    double a=u[j+N],re=cc[t]*b+ss[t]*a,im=cc[t]*a-ss[t]*b;
    obs[1+5*k]=re;obs[2+5*k]=im;obs[3+5*k]=b*b+a*a;
    obs[4+5*k]=re*(mass-ref);obs[5+5*k]=im*(mass-ref);
   }
  }
 }
 for(int k=0;k<D;k++){
  double z=reduce(obs[k]);
  if(!threadIdx.x)part[gridDim.x*k+blockIdx.x]=z;
 }
}
__global__ void finish(double *part,int n,double *result){
 double x=0.;for(int i=threadIdx.x;i<n;i+=BS)x+=part[blockIdx.x*n+i];
 x=reduce(x);
 if(!threadIdx.x)result[blockIdx.x]=x;
}
void batch(int m,int seed,int grouping,int balanced){
 int N=5*m*m*m,B=(N+BS-1)/BS,g=grouping?40:1,cells=N/g,T=49;
 vector<signed char> mask(N);
 vector<int> order(cells);iota(order.begin(),order.end(),0);mt19937 rng(seed);
 for(int i=0;i<cells/10;i++){
    unsigned n=cells-i,r=rng();while(r<(-n)%n)r=rng();
    swap(order[i],order[i+r%n]);int k=order[i],v=balanced && i%2?-1:1;
    if(!grouping)mask[k]=v;
    else{
      int b=m/2;
      for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int z=0;z<5;z++)for(int w=0;w<2;w++)
      mask[(((2*(k/b/b)+x)*m+2*(k/b%b)+y)*5+z)*m+2*(k%b)+w]=v;
    }
 }
 signed char *flags;double *u,*p,*part,*out;
 CK(cudaMalloc(&flags,N));CK(cudaMemcpy(flags,mask.data(),N,cudaMemcpyHostToDevice));
 CK(cudaMalloc(&u,56ULL*N));CK(cudaMalloc(&p,56ULL*N));CK(cudaMalloc(&part,8ULL*D*B));CK(cudaMalloc(&out,8ULL*D*T));
 for(double amp:{.15,.015,.0015,.00015,0.}){
   if(amp==0 && (seed!=1||grouping||balanced))continue;
   init<<<B,BS>>>(u,p,flags,m,N,amp);
   double b=.5,z=.5;
   for(int t=0;t<T;t++){
      double l=log(b*b);
      step<<<B,BS>>>(u,p,part,m,N,.8-.1*l);
      finish<<<D,BS>>>(part,B,out+D*t);
      double next=2*b-z+.04*(-b+.1*b*l);z=b;b=next;swap(u,p);
   }
   vector<double> vals(D*T);
   CK(cudaGetLastError());CK(cudaMemcpy(vals.data(),out,8ULL*D*T,cudaMemcpyDeviceToHost));
   for(int t=0;t<T;t++){
     printf("%d %d %d %d %.8g %d",m,seed,grouping,balanced,amp,t);
     for(int j=0;j<D;j++){double x=vals[t*D+j]/N;if(!isfinite(x))exit(3);printf(" %.17g",x);}
     puts("");
   }
   fflush(stdout);
 }
 CK(cudaFree(flags));CK(cudaFree(u));CK(cudaFree(p));CK(cudaFree(part));CK(cudaFree(out));
 fprintf(stderr,"completed L%d seed%d blocks%d balanced%d\n",m,seed,grouping,balanced);
}
int main(){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 4;
 double c[60],s[60],r[3],im[3],k[3]={M_PI/10,2*M_PI/5,4*M_PI/5};
 for(int j=0;j<3;j++){
   for(int i=0;i<20;i++){c[20*j+i]=cos(k[j]*i);s[20*j+i]=sin(k[j]*i);}
   double a=-2*asin(.1*sqrt(.8-.1*log(.25)+4*pow(sin(k[j]/2),2)));
   r[j]=cos(a);im[j]=sin(a);
 }
 CK(cudaMemcpyToSymbol(cc,c,sizeof c));CK(cudaMemcpyToSymbol(ss,s,sizeof s));
 CK(cudaMemcpyToSymbol(pr,r,sizeof r));CK(cudaMemcpyToSymbol(pi0,im,sizeof im));
 for(int m:{40,80,160,240})for(int seed=1;seed<=3;seed++)for(int g:{0,1})for(int b:{0,1})batch(m,seed,g,b);
}
