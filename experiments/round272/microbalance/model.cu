#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
constexpr int n=SIDE,M=n,BS=256,d=REF,prep=200*d,readlen=280*d,nrec=12;
constexpr unsigned V=1u*M*n*n,NB=(V+BS-1)/BS;
constexpr int L=50,A=M*n,N=L*A,NS=N+20*A,NF=N+10*A;
static_assert(n%L==0&&M*1LL*n*n+BS<4294967296LL);
constexpr double K0=.20890894205034952,K=K0/(d*d),H=1+K0-K,C=12*(1+K0),gamma0=GAMMA0;
#define OK(f) do{cudaError_t er=f;if(er){fprintf(stderr,"CUDA %d: %s\n",__LINE__,cudaGetErrorString(er));exit(1);}}while(0)
__constant__ double wave[5],co[5],sn[5];
__device__ int fault;
__device__ int wrap(int i){return i<0?i+n:i>=n?i-n:i;}
__device__ int center(int i){return i>n/2?i-n:i;}
__device__ unsigned point(int x,int y,int w){
 x=wrap(x);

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
 double z=.05*wave[x%5]*envelope(sqrt(double(center(x)*center(x)+y*y+w*w))/(60*d));
 a[i]=p[i]=0.;u[i]=make_double2(z,0);v[i]=make_double2(z*re,z*im);
}
__global__ void inject(double*a,double*p,double2*u,double2*v,int mode,int sign,int offset){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int w=center(wrap(i/M/n+100*d)),x=center(wrap(int(i%M)-5*d*offset)),y=center(i/M%n);
 double z=.0002*sign*cos(.2*w/d)*envelope(fabs(double(w))/(15*d))*envelope(sqrt(double(x*x+y*y))/(30*d));
 if(mode==1){a[i]+=z;p[i]+=z;}
 else{a[i]=p[i]=z;u[i]=v[i]=make_double2(0.,0.);}
}
__device__ double lap(const double*a,unsigned i,int x,int y,int w){
 double s=0.,t=0.;
 #pragma unroll
 for(int axis=0;axis<3;axis++){
  s+=a[neighbor(i,x,y,w,axis,1)]+a[neighbor(i,x,y,w,axis,-1)];
  t+=a[neighbor(i,x,y,w,axis,5)]+a[neighbor(i,x,y,w,axis,-5)];
 }
 return C*.5*a[i]-K*s-H*t;
}
__global__ void filtered(const double*a,double*S,int start){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=NS)return;
 unsigned i=k%A+1u*A*wrap(start+k/A-10);
 S[k]=a[i]-lap(a,i,i%M,i/M%n,i/M/n)/C;
}
__global__ void matter(const double*S,const double2*u,double2*v,double*src,double*direct,double*stab,double f,int start){
 int id=blockIdx.x*BS+threadIdx.x;if(id>=NF)return;
 int x=id%M,y=id/M%n,w=wrap(start+id/A-5);
 unsigned i=id%A+1u*A*w;
 double z=S[id+5*A],inv=rsqrt(1.+z*z),b=z*inv;
 double2 q=u[i];
 double rx=0,ry=0,tx=0,ty=0,F=0,E=0,B=0;
 #pragma unroll 1
 for(int k=0;k<4;k++){
  int j=k==0?1:k==1?-1:k==2?4:-4;
  double weight=k<2?.8*K:.2*K;
  #pragma unroll
  for(int axis=0;axis<3;axis++){
   unsigned l=neighbor(i,x,y,w,axis,j);
   double a=S[neighbor(id+5*A,x,y,id/A+5,axis,j)];double2 r=u[l];
   if(axis==1){
    double cs=co[x%5],si=(k==0||k==3?1.:-1.)*sn[x%5];
    r=make_double2(r.x*cs-r.y*si,r.y*cs+r.x*si);
   }
   double mu=weight*(b+a*rsqrt(1.+a*a));
   double dx=q.x-r.x,dy=q.y-r.y,dz=z-a;
   if(k<2){rx+=K*dx;ry+=K*dy;}
   tx+=mu*dx;ty+=mu*dy;if(k<2)F+=K*(b+a*rsqrt(1.+a*a))*dz;
   E+=.25*weight*(dx*dx+dy*dy);if(k<2){E+=.5*K*dz*dz;B+=.5*K*dz*dz;}
  }
 }
 #pragma unroll
 for(int axis=0;axis<3;axis++){
  double2 r=u[neighbor(i,x,y,w,axis,5)],s=u[neighbor(i,x,y,w,axis,-5)];
  rx+=H*(2*q.x-r.x-s.x);ry+=H*(2*q.y-r.y-s.y);
  for(int j=-5;j<=5;j+=10){
   double a=S[neighbor(id+5*A,x,y,id/A+5,axis,j)];
   double dz=z-a;
   F+=H*(b+a*rsqrt(1.+a*a))*dz;E+=.5*H*dz*dz;B+=.5*H*dz*dz;
  }
 }
 direct[id]=gamma0*(F+inv*inv*inv*B);stab[id]=-z*z*z*z*z/(d*d*d*d);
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
constexpr int planes=n*n,blocks=384;
constexpr double h=.2/d,C0=K+25*H,c2=.04*C0;
__device__ double checker(int t){
 return (t&3)==1||(t&3)==2?1+.04*(-.8+.2*log(84.79318771573914)):1.;
}
__device__ double read(const double*a,const double*b,unsigned i){return (a[i]-b[i])/.0004;}
__device__ double derivative(const double*a,const double*b,unsigned i,int x){
 return (read(a,b,i+(x==n-1?1-n:1))-read(a,b,i+(x==0?n-1:-1)))/(.4/d);
}
__device__ double mask(int w){return w< -40*d||w>100*d?0.:(w== -40*d||w==100*d?.5:1.);}
__device__ double prefactor(){
 double e=checker(1);
 return 1./(h*C0*.5*(1+e*e));
}
template<int size> __device__ void store(double*out,double (&s)[size]){
 __shared__ double tmp[BS];
 for(int k=0;k<size;k++){
  tmp[threadIdx.x]=s[k];__syncthreads();
  for(int j=BS/2;j;j/=2){
   if(threadIdx.x<j)tmp[threadIdx.x]+=tmp[threadIdx.x+j];
   __syncthreads();
  }
  if(threadIdx.x==0)out[k*blocks+blockIdx.x]+=tmp[0];
  __syncthreads();
 }
}
__device__ double filt(const double*z,int k,int x,int y,int w){
 return z[k]-lap(z,k,x,y,w)/C;
}
__global__ void force(const double*a,const double*b,const double*src,const double*direct,const double*stab,double*out,int start,int sign){
 double s[3]={};
 for(int k=blockIdx.x*BS+threadIdx.x;k<N;k+=blocks*BS){
  int w=center(start+k/A);
  if(!mask(w))continue;
  int x=k%n,y=k/n%n,r=k/A+5,id=k+5*A;
  double f=-prefactor()*sign*mask(w)*derivative(a,b,k+A*start,x)/.0004;
  s[0]+=f*filt(src,id,x,y,r);
  s[1]+=f*filt(direct,id,x,y,r);
  s[2]+=f*filt(stab,id,x,y,r);
 }
 store(out,s);
}
__global__ void moment(const double*a,const double*b,const double*p,const double*r,double*out,int start){
 double s[5]={};
 for(int k=blockIdx.x*BS+threadIdx.x;k<N;k+=blocks*BS){
  unsigned i=k+1u*start*A;
  int z=i/A,w=center(z),x=k%n;
  double m=mask(w);
  if(!m)continue;
  double U=read(a,b,i),X=derivative(a,b,i,x);
  s[0]-=X*m*(read(p,r,i)-U)*prefactor()*h/.04;
  for(int q=0;q<2;q++){
   int step=q?5:1;
   double coeff=X*prefactor()*(q?H:K);
   if(w+step>=100*d)s[1+q]+=coeff*(m-mask(w+step))*(read(a,b,i+step*A)-U);
   if(w-step<=-40*d)s[3+q]-=coeff*(m-mask(w-step))*(read(a,b,i-step*A)-U);
  }
 }
 store(out+3*blocks,s);
}
__global__ void cache(const double*p,const double*r,double*old){
 unsigned k=blockIdx.x*BS+threadIdx.x;if(k<planes)old[k]=read(p,r,100*d*A+k);
}
__global__ void probe(const double*a,const double*b,const double*p,const double*r,const double*old,double*out,int t){
 double s[4]={};
 for(int k=blockIdx.x*BS+threadIdx.x;k<planes;k+=blocks*BS){
  unsigned i=k+100*d*A;
  int x=k%n,y=k/n;
  double dx=derivative(a,b,i,x)/checker(t);
  double dy=(read(a,b,i+(y==n-1?n-planes:n))-read(a,b,i+(y==0?planes-n:-n)))/(.4/d*checker(t));
  double dw=(read(a,b,i+A)-read(a,b,i-A))/(.4/d*checker(t));
  double dt=(read(p,r,i)/checker(t+1)-old[k]/checker(t-1))/(.4/d*sqrt(c2));
  int off=center(wrap(x-80*d));
  s[0]+=dx*dw;s[1]+=.5*(dt*dt+dw*dw-dx*dx-dy*dy);
  s[2]-=dt*dw;s[3]-=dt*dw*(2*off==n?0.:off*h);
 }
 store(out+8*blocks,s);
}
int main(){
 int cases;double re,im,cell[5],cs[5],si[5];
 if(scanf("%d%lf%lf",&cases,&re,&im)!=3)return 1;
 for(int k=0;k<5;k++){if(scanf("%lf",cell+k)!=1)return 1;cs[k]=cos(2*M_PI*k/5);si[k]=sin(2*M_PI*k/5);}
 size_t avail,total;OK(cudaMemGetInfo(&avail,&total));
 const size_t size=size_t(readlen)*blocks*nrec;
 size_t need=96ULL*V+8ULL*(NS+3*NF+planes+size);
 fprintf(stderr,"memory %zu free %zu needed\n",avail,need);
 if(need>.95*avail||need+7000000000ULL>avail)return 9;
 OK(cudaMemcpyToSymbol(co,cs,40));OK(cudaMemcpyToSymbol(sn,si,40));OK(cudaMemcpyToSymbol(wave,cell,40));
 int bad=0;OK(cudaMemcpyToSymbol(fault,&bad,4));
 double*a[2],*p[2],*S,*src,*direct,*stab,*old,*out;double2*u[2],*v[2];
 for(int j=0;j<2;j++){
  OK(cudaMalloc(&a[j],8ULL*V));OK(cudaMalloc(&p[j],8ULL*V));
  OK(cudaMalloc(&u[j],16ULL*V));OK(cudaMalloc(&v[j],16ULL*V));
 }
 OK(cudaMalloc(&S,8ULL*NS));OK(cudaMalloc(&src,8ULL*NF));OK(cudaMalloc(&direct,8ULL*NF));OK(cudaMalloc(&stab,8ULL*NF));OK(cudaMalloc(&old,8ULL*planes));
 OK(cudaMalloc(&out,8ULL*size));
 vector<double> records(size);
 auto step=[&](int t,bool active){
  double f=-.8+.2*log(t%4==1||t%4==2?35.209983648649875:84.79318771573914);
  double*row=out+size_t(active?t-prep:0)*nrec*blocks;
  if(active)cache<<<(planes+BS-1)/BS,BS>>>(p[0],p[1],old);
  for(int start=0;start<n;start+=L){
   bool test=active&&(start<=100*d||start+L>n-40*d);
   for(int j=0;j<(active?2:1);j++){
    filtered<<<(NS+BS-1)/BS,BS>>>(a[j],S,start);
    matter<<<(NF+BS-1)/BS,BS>>>(S,u[j],v[j],src,direct,stab,f,start);
    neutral<<<(N+BS-1)/BS,BS>>>(a[j],p[j],src,f,start);
    if(test)force<<<blocks,BS>>>(a[0],a[1],src,direct,stab,row,start,j?-1:1);
   }
   if(test)moment<<<blocks,BS>>>(a[0],a[1],p[0],p[1],row,start);
  }
  if(active)probe<<<blocks,BS>>>(a[0],a[1],p[0],p[1],old,row,t-prep);
  for(int j=0;j<(active?2:1);j++){swap(a[j],p[j]);swap(u[j],v[j]);}
  if(t%32==31){OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return false;}
  return true;
 };
 for(int k=0;k<cases;k++){
  int mode;if(scanf("%d",&mode)!=1)return 1;
  OK(cudaMemset(out,0,8ULL*size));
  if(mode==1){
   source<<<NB,BS>>>(a[0],p[0],u[0],v[0],re,im);
   for(int t=0;t<prep;t++){if(!step(t,false))return 7;if(t%80==0)fprintf(stderr,"prep %d\n",t);}
   auto copy=[&](void*x,void*y,size_t len){OK(cudaMemcpy(y,x,len*V,cudaMemcpyDeviceToDevice));};
   copy(a[0],a[1],8);copy(p[0],p[1],8);copy(u[0],u[1],16);copy(v[0],v[1],16);
  }
  for(int j=0;j<2;j++)inject<<<NB,BS>>>(a[j],p[j],u[j],v[j],mode,j?-1:1,16);
  for(int t=0;t<readlen;t++){
   if(!step(t+prep,true))return 7;
   if(t%80==0)fprintf(stderr,"evolve %d %d\n",mode,t);
  }
  OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return 7;
  OK(cudaMemcpy(records.data(),out,size*8,cudaMemcpyDeviceToHost));
  for(int j=0;j<readlen*nrec;j++){
   double z=0;for(int i=0;i<blocks;i++)z+=records[blocks*j+i];
   if(fwrite(&z,8,1,stdout)!=1)return 2;
  }
  fflush(stdout);fprintf(stderr,"trial %d\n",mode);
 }
}
