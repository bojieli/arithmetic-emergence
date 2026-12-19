#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
constexpr int n=SIDE,M=n/2+1,BS=256,d=REF,prep=200*d,readlen=240*d,nrec=3*2*27;
constexpr unsigned V=1u*M*n*n,NB=(V+BS-1)/BS;
constexpr int L=50,A=M*n,N=L*A,NS=N+20*A,NF=N+10*A;
static_assert(n%L==0&&M*1LL*n*n+BS<4294967296LL);
constexpr double K0=.20890894205034952,K=K0/(d*d),H=1+K0-K,C=12*(1+K0),gamma0=.032,Kx=.1562399186263294/(d*d);
#define OK(f) do{cudaError_t er=f;if(er){fprintf(stderr,"CUDA %d: %s\n",__LINE__,cudaGetErrorString(er));exit(1);}}while(0)

__device__ int fault;
__device__ int wrap(int i){return i<0?i+n:i>=n?i-n:i;}
__device__ int center(int i){return i>n/2?i-n:i;}
__device__ unsigned point(int x,int y,int w){
 x=wrap(x);
 if(x>n/2)x=n-x;
 return x+1u*M*(wrap(y)+n*wrap(w));
}
__device__ unsigned neighbor(unsigned i,int x,int y,int w,int axis,int h){
 return axis==0?point(x+h,y,w):axis==1?i+M*(wrap(y+h)-y):i+1u*M*n*(wrap(w+h)-w);
}
__device__ double envelope(double r){
 return r>=3?0.:exp(-.5*r*r)*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
}
__global__ void source(double*a,double*p,int phase,double re,double im){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int x=i%M,y=center(i/M%n),w=center(i/M/n);
 double z=.05*sqrt(.3006716653840582)*envelope(sqrt(double(x*x+y*y+w*w))/(60*d));
 double q=2*M_PI*(y%5)/5+phase*M_PI/4;
 a[i]=z*cos(q);p[i]=z*(re*cos(q)-im*sin(q));
}
__global__ void inject(double*a,double*p,int phase,int sign){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int w=i/M/n;
 double z=.0002*sign*envelope(fabs(double(center(wrap(w+100*d))))/(15*d));
 if(phase>=0){a[i]+=z;p[i]+=z;}else{a[i]=p[i]=z;}
}
__device__ double lap(const double*a,unsigned i,int x,int y,int w){
 double s=0.,t=0.;
 #pragma unroll
 for(int axis=0;axis<3;axis++){
  s+=a[neighbor(i,x,y,w,axis,1)]+a[neighbor(i,x,y,w,axis,-1)];
  t+=a[neighbor(i,x,y,w,axis,5)]+a[neighbor(i,x,y,w,axis,-5)];
 }
 double correction=0.;
 for(int j=-1;j<=1;j+=2)correction+=a[neighbor(i,x,y,w,1,j)]-a[neighbor(i,x,y,w,1,5*j)];
 return C*.5*a[i]-K*s-H*t+(K-Kx)*correction;
}
__global__ void filtered(const double*a,double*S,int start){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=NS)return;
 unsigned i=k%A+1u*A*wrap(start+k/A-10);
 S[k]=a[i]-lap(a,i,i%M,i/M%n,i/M/n)/C;
}
__global__ void force(const double*S,double*src){
 int id=blockIdx.x*BS+threadIdx.x;if(id>=NF)return;
 int x=id%M,y=id/M%n,w=id/A+5;
 double z=S[id+5*A],inv=rsqrt(1.+z*z),b=z*inv;
 double F=0.,E=0.;
 #pragma unroll
 for(int axis=0;axis<3;axis++){
  double kr=axis==1?Kx:K;
  #pragma unroll
  for(int k=0;k<4;k++){
   int j=k==0?1:k==1?-1:k==2?5:-5;
   double weight=k<2?kr:1+K0-kr;
   double r=S[neighbor(id+5*A,x,y,w,axis,j)],dz=z-r;
   F+=weight*(b+r*rsqrt(1.+r*r))*dz;
   E+=.5*weight*dz*dz;
  }
 }
 src[id]=gamma0*(F+inv*inv*inv*E)-z*z*z*z*z/(d*d*d*d);
}
__global__ void neutral(const double*a,double*p,const double*src,double f,int start){
 int id=blockIdx.x*BS+threadIdx.x;if(id>=N)return;
 unsigned i=id+1u*A*start;
 int x=i%M,y=i/M%n,w=i/M/n;
 double u=2*a[i]-p[i]+.04*(f*a[i]-lap(a,i,x,y,w)+src[id+5*A]-lap(src,id+5*A,x,y,id/A+5)/C);
 if(!isfinite(u)||fabs(u)>1.)atomicExch(&fault,1);
 p[i]=u;
}
__global__ void readout(const double*a,double*out){
 int j=blockIdx.x,w=(18+2*(j/54))*5*d;
 int axis=(j/27)%2,b=(j%27-13)*10*d;
 double z=0;
 for(int k=threadIdx.x;k<441;k+=BS){
  int x=k%21-10,y=k/21-10;
  if(x*x+y*y<=100)z+=a[point(x*d+(axis?b:0),y*d+(axis?0:b),w)]/317.;
 }
 __shared__ double tmp[BS];
 tmp[threadIdx.x]=z;__syncthreads();
 for(int k=BS/2;k;k/=2){
  if(threadIdx.x<k)tmp[threadIdx.x]+=tmp[threadIdx.x+k];
  __syncthreads();
 }
 if(!threadIdx.x)out[j]=tmp[0];
}
int main(){
 int cases;double re,im;
 if(scanf("%d%lf%lf",&cases,&re,&im)!=3)return 1;
 size_t avail,total;
 OK(cudaMemGetInfo(&avail,&total));
 size_t need=32ULL*V+8ULL*(NS+NF)+(readlen+1)*nrec*8ULL;
 fprintf(stderr,"memory %zu free %zu needed %zu host\n",avail,need,size_t(0));
 if(need>.95*avail||need+7000000000ULL>avail)return 9;
 int bad=0;OK(cudaMemcpyToSymbol(fault,&bad,4));
 double*a,*p,*S,*src,*out;
 OK(cudaMalloc(&a,8ULL*V));OK(cudaMalloc(&p,8ULL*V));
 OK(cudaMalloc(&S,8ULL*NS));OK(cudaMalloc(&src,8ULL*NF));
 vector<double> records((readlen+1)*nrec);OK(cudaMalloc(&out,records.size()*8));

 auto step=[&](int t){
  double f=-.8+.2*log(t%4==1||t%4==2?35.209983648649875:84.79318771573914);
  for(int start=0;start<n;start+=L){
   filtered<<<(NS+BS-1)/BS,BS>>>(a,S,start);
   force<<<(NF+BS-1)/BS,BS>>>(S,src);
   neutral<<<(N+BS-1)/BS,BS>>>(a,p,src,f,start);
  }
  swap(a,p);
  if(t%32==31){
   OK(cudaMemcpyFromSymbol(&bad,fault,4));
   if(bad){fprintf(stderr,"excursion at %d\n",t);exit(7);}
  }
 };
 double*sa,*sp;
 OK(cudaMalloc(&sa,8ULL*V));OK(cudaMalloc(&sp,8ULL*V));
 for(int k=0;k<cases;k++){
  int phase;if(scanf("%d",&phase)!=1)return 1;
  if(phase>=0){
   source<<<NB,BS>>>(a,p,phase,re,im);
   for(int t=0;t<prep;t++){step(t);}
   OK(cudaMemcpy(sa,a,8ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(sp,p,8ULL*V,cudaMemcpyDeviceToDevice));
  }
  for(int sign=1;sign>=-1;sign-=2){
   if(sign<0&&phase>=0){
    OK(cudaMemcpy(a,sa,8ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(p,sp,8ULL*V,cudaMemcpyDeviceToDevice));
   }
   inject<<<NB,BS>>>(a,p,phase,sign);
   for(int t=0;t<=readlen;t++){
    readout<<<nrec,BS>>>(a,out+t*nrec);
    if(t<readlen)step(prep+t);
   }
   OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return 7;
   OK(cudaMemcpy(records.data(),out,records.size()*8,cudaMemcpyDeviceToHost));
   if(fwrite(records.data(),8,records.size(),stdout)!=records.size())return 2;fflush(stdout);
   fprintf(stderr,"trial %d %d\n",phase,sign);
  }
 }
}
