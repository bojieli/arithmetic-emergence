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
constexpr double K0=.20890894205034952,K=K0/(d*d),H=1+K0-K,C=12*(1+K0),gamma0=.032;
constexpr double Kx=KAXIS/(d*d),Hx=1+K0-Kx;
#define OK(f) do{cudaError_t er=f;if(er){fprintf(stderr,"CUDA %d: %s\n",__LINE__,cudaGetErrorString(er));exit(1);}}while(0)
__constant__ double wave[5],co[5],sn[5];
__device__ int fault;
__device__ int wrap(int i){return i<0?i+n:i>=n?i-n:i;}
__device__ int center(int i){return i>n/2?i-n:i;}
__device__ unsigned point(int x,int y,int w){
 x=wrap(x);
 if(x>n/2){x=n-x;y=-y;}
 return x+1u*M*(wrap(y)+n*wrap(w));
}
__device__ unsigned neighbor(unsigned i,int x,int y,int w,int axis,int h){
 return axis==0?point(x+h,y,w):axis==1?i+M*(wrap(y+h)-y):i+1u*M*n*(wrap(w+h)-w);
}
__device__ double envelope(double r){
 return r>=3?0.:exp(-.5*r*r)*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
}
__global__ void source(double*a,double*p,double2*u,double2*v,double re,double im){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int x=i%M,y=center(i/M%n),w=center(i/M/n);
 double z=.05*wave[x%5]*envelope(sqrt(double(x*x+y*y+w*w))/(60*d));
 a[i]=p[i]=0.;u[i]=make_double2(z,0);v[i]=make_double2(z*re,z*im);
}
__global__ void inject(double*a,double*p,double2*u,double2*v,int mode,int sign){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int w=i/M/n;
 double z=.0002*sign*envelope(fabs(double(center(wrap(w+100*d))))/(15*d));
 if(mode==1){a[i]+=z;p[i]+=z;}
 else{a[i]=p[i]=z+(mode==4?.0001:0.);u[i]=v[i]=make_double2(0.,0.);}
}
__device__ double lap(const double*a,unsigned i,int x,int y,int w){
 double s=0.,t=0.;
 #pragma unroll
 for(int axis=0;axis<3;axis++){
  s+=a[neighbor(i,x,y,w,axis,1)]+a[neighbor(i,x,y,w,axis,-1)];
  t+=a[neighbor(i,x,y,w,axis,5)]+a[neighbor(i,x,y,w,axis,-5)];
 }
 double correction=0.;
 for(int j=-1;j<=1;j+=2)correction+=a[point(x+j,y,w)]-a[point(x+5*j,y,w)];
 return C*.5*a[i]-K*s-H*t+(K-Kx)*correction;
}
__global__ void filtered(const double*a,double*S,int start){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=NS)return;
 unsigned i=k%A+1u*A*wrap(start+k/A-10);
 S[k]=a[i]-lap(a,i,i%M,i/M%n,i/M/n)/C;
}
__global__ void matter(const double*S,const double2*u,double2*v,double*src,double f,int start){
 int id=blockIdx.x*BS+threadIdx.x;if(id>=NF)return;
 int x=id%M,y=id/M%n,w=wrap(start+id/A-5);
 unsigned i=id%A+1u*A*w;
 double z=S[id+5*A],inv=rsqrt(1.+z*z),b=z*inv;
 double2 q=u[i];
 double rx=0,ry=0,tx=0,ty=0,F=0,E=0;
 #pragma unroll 1
 for(int k=0;k<4;k++){
  int j=k==0?1:k==1?-1:k==2?4:-4;

  #pragma unroll
  for(int axis=0;axis<3;axis++){
   const double K=axis==0?Kx:K0/(d*d);double weight=k<2?.8*K:.2*K;
   unsigned l=neighbor(i,x,y,w,axis,j);
   double a=S[neighbor(id+5*A,x,y,id/A+5,axis,j)];double2 r=u[l];
   double mu=weight*(b+a*rsqrt(1.+a*a));
   double dx=q.x-r.x,dy=q.y-r.y,dz=z-a;
   if(k<2){rx+=K*dx;ry+=K*dy;}
   tx+=mu*dx;ty+=mu*dy;if(k<2)F+=K*(b+a*rsqrt(1.+a*a))*dz;
   E+=.25*weight*(dx*dx+dy*dy);if(k<2)E+=.5*K*dz*dz;
  }
 }
 #pragma unroll
 for(int axis=0;axis<3;axis++){
  const double H=axis==0?Hx:1+K0-K;
  double2 r=u[neighbor(i,x,y,w,axis,5)],s=u[neighbor(i,x,y,w,axis,-5)];
  rx+=H*(2*q.x-r.x-s.x);ry+=H*(2*q.y-r.y-s.y);
  for(int j=-5;j<=5;j+=10){
   double a=S[neighbor(id+5*A,x,y,id/A+5,axis,j)];
   double dz=z-a;
   F+=H*(b+a*rsqrt(1.+a*a))*dz;E+=.5*H*dz*dz;
  }
 }
 src[id]=gamma0*(F+inv*inv*inv*E)-z*z*z*z*z/(d*d*d*d);
 if(id<5*A||id>=N+5*A)return;
 double2 p=v[i];
 double a=2*q.x-p.x+.04*(f*q.x-rx+gamma0*tx),g=2*q.y-p.y+.04*(f*q.y-ry+gamma0*ty);
 if(!isfinite(a)||!isfinite(g)||a*a+g*g>1.)atomicExch(&fault,1);
 v[i]=make_double2(a,g);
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
  if(x*x+y*y<=100)z+=a[point(x*d+(axis?0:b),y*d+(axis?b:0),w)]/317.;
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
 int cases;double re,im,cell[5],cs[5],si[5];
 if(scanf("%d%lf%lf",&cases,&re,&im)!=3)return 1;
 for(int k=0;k<5;k++){if(scanf("%lf",cell+k)!=1)return 1;cs[k]=cos(2*M_PI*k/5);si[k]=sin(2*M_PI*k/5);}
 size_t avail,total;
 OK(cudaMemGetInfo(&avail,&total));
 size_t need=48ULL*V+8ULL*(NS+NF)+(readlen+1)*nrec*8ULL;
 fprintf(stderr,"memory %zu free %zu needed %zu host\n",avail,need,size_t(48ULL*V));
 if(need>.95*avail||need+7000000000ULL>avail)return 9;
 OK(cudaMemcpyToSymbol(co,cs,40));OK(cudaMemcpyToSymbol(sn,si,40));OK(cudaMemcpyToSymbol(wave,cell,40));
 int bad=0;OK(cudaMemcpyToSymbol(fault,&bad,4));
 double*a,*p,*S,*src,*out;double2*u,*v;
 OK(cudaMalloc(&a,8ULL*V));OK(cudaMalloc(&p,8ULL*V));
 OK(cudaMalloc(&u,16ULL*V));OK(cudaMalloc(&v,16ULL*V));
 OK(cudaMalloc(&S,8ULL*NS));OK(cudaMalloc(&src,8ULL*NF));
 vector<double> records((readlen+1)*nrec);OK(cudaMalloc(&out,records.size()*8));
 source<<<NB,BS>>>(a,p,u,v,re,im);
 auto step=[&](int t){
  double f=-.8+.2*log(t%4==1||t%4==2?35.209983648649875:84.79318771573914);
  for(int start=0;start<n;start+=L){
   filtered<<<(NS+BS-1)/BS,BS>>>(a,S,start);
   matter<<<(NF+BS-1)/BS,BS>>>(S,u,v,src,f,start);
   neutral<<<(N+BS-1)/BS,BS>>>(a,p,src,f,start);
  }
  swap(a,p);swap(u,v);
  if(t%32==31){
   OK(cudaMemcpyFromSymbol(&bad,fault,4));
   if(bad){fprintf(stderr,"excursion at %d\n",t);exit(7);}
  }
 };
 for(int t=0;t<prep;t++){step(t);if(t%80==0)fprintf(stderr,"prep %d\n",t);}
 double*host=(double*)malloc(48ULL*V);
 if(!host)return 8;
 auto checkpoint=[&](bool save){
  auto copy=[&](void*x,size_t offset,size_t size){
   double*b=host+offset*V;
   if(save){OK(cudaMemcpy(b,x,size*V*8,cudaMemcpyDeviceToHost));}
   else{OK(cudaMemcpy(x,b,size*V*8,cudaMemcpyHostToDevice));}
  };
  copy(a,0,1);copy(p,1,1);copy(u,2,2);copy(v,4,2);
 };
 checkpoint(true);
 for(int k=0;k<cases;k++){
  int mode,sign;if(scanf("%d%d",&mode,&sign)!=2)return 1;
  if(k&&mode==1)checkpoint(false);
  inject<<<NB,BS>>>(a,p,u,v,mode,sign);
  for(int t=0;t<=readlen;t++){
   readout<<<nrec,BS>>>(a,out+t*nrec);
   if(t<readlen)step(prep+t);
   if(t%160==0)fprintf(stderr,"evolve %d %d\n",k,t);
  }
  OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return 7;
  OK(cudaMemcpy(records.data(),out,records.size()*8,cudaMemcpyDeviceToHost));
  if(fwrite(records.data(),8,records.size(),stdout)!=records.size())return 2;fflush(stdout);
  fprintf(stderr,"trial %d %d\n",mode,sign);
 }
 free(host);
}
