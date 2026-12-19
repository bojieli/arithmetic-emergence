#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
constexpr int n=SIDE,M=n,BS=256,d=REF,prep=200*d,readlen=280*d,nrec=24;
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
__global__ void inject(double*a,double*p,double2*u,double2*v,int mode,int sign,int offset,int route,double omega,double vg){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int w=center(wrap(i/M/n+100*d)),x=center(wrap(int(i%M)-5*d*offset)),y=center(i/M%n);
 double z=.0002*sign*cos(.2*w/d)*envelope(fabs(double(w))/(15*d))*envelope(sqrt(double(x*x+y*y))/(30*d));
 double h=.2*route/d;
 double prior=route==0?z:.0002*sign*cos(.2*w/d+omega*h)*envelope(fabs(.2*w/d+vg*h)/3)*envelope(sqrt(double(x*x+y*y))/(30*d));
 if(mode==1){a[i]+=z;p[i]+=prior;}
 else{a[i]=z;p[i]=prior;u[i]=v[i]=make_double2(0.,0.);}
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
   E+=.25*weight*(dx*dx+dy*dy);if(k<2)E+=.5*K*dz*dz;
  }
 }
 #pragma unroll
 for(int axis=0;axis<3;axis++){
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
constexpr unsigned plane=n*n;
constexpr size_t dataLen=3ull*plane*(readlen+1);
constexpr int chunks=512;
__global__ void slice(const double*a,double*record,int sign,double e){
 unsigned k=blockIdx.x*BS+threadIdx.x;if(k>=3*plane)return;
 double q=a[(100u*d-1)*plane+k]/(.0004*e);
 record[k]=sign>0?q:record[k]-q;
}
__global__ void observe(const double*field,double*out,int offset,const double*prev,double e){
 double c=sqrt(.04*(K+25*H));
 double accum[nrec]={};
 for(unsigned i=blockIdx.x*BS+threadIdx.x;i<plane;i+=BS*chunks){
  int x=i%n,y=i/n;
  int u=center(wrap(x-offset*5*d)),v=center(y);
  double X=(2*u==n?0.:.2*u/d),Y=(2*v==n?0.:.2*v/d);
  auto ptr=field+i;
  double s=2.5*d;
  double dx=(ptr[x==n-1?1-n:1]-ptr[x==0?n-1:-1])*s;
  double dy=(ptr[y==n-1?n-n*n:n]-ptr[y==0?n*n-n:-n])*s;
  double dw=(ptr[int(plane)]-ptr[-int(plane)])*s;
  double dt=(ptr[int(3*plane)]-ptr[-int(3*plane)])*s/c;
  double mean=prev[100u*d*plane+i]/e+.0002*ptr[0];
  double pos=.25*(dt-dw)*(dt-dw),neg=.25*(dt+dw)*(dt+dw);
  accum[20]+=pos;accum[21]+=neg;accum[22]+=X*pos;accum[23]+=X*neg;
  for(int j=0;j<2;j++){
   double gain=j?1-2*gamma0*(1.0017763368134887/1.0000092692679048)*mean:1.;
   double f=-gain*dw*dt;
   int k=j*10;
   accum[k]+=f;
   accum[k+1]+=.5*(dt*dt+gain*(dw*dw-dx*dx-dy*dy));
   accum[k+2]+=gain*dw*dx;accum[k+3]+=gain*dw*dy;
   accum[k+4]-=gain*dt*dx;accum[k+5]-=gain*dt*dy;
   accum[k+6]+=f*X;accum[k+7]+=f*Y;
   accum[k+8]+=f*X*X;accum[k+9]+=f*Y*Y;
  }
 }
 __shared__ double tmp[BS];
 for(int j=0;j<nrec;j++){
  tmp[threadIdx.x]=accum[j];__syncthreads();
  for(int k=BS/2;k;k/=2){
   if(threadIdx.x<k)tmp[threadIdx.x]+=tmp[threadIdx.x+k];
   __syncthreads();
  }
  if(!threadIdx.x)out[j*chunks+blockIdx.x]=tmp[0];
  __syncthreads();
 }
}
int main(){
 int cases;double re,im,cell[5],cs[5],si[5];
 if(scanf("%d%lf%lf",&cases,&re,&im)!=3)return 1;
 for(int k=0;k<5;k++){if(scanf("%lf",cell+k)!=1)return 1;cs[k]=cos(2*M_PI*k/5);si[k]=sin(2*M_PI*k/5);}
 double omega,vg;if(scanf("%lf%lf",&omega,&vg)!=2)return 1;
 size_t avail,total;
 OK(cudaMemGetInfo(&avail,&total));
 size_t need=48ULL*V+8ULL*(NS+NF)+chunks*(readlen+1)*nrec*8ULL+8ULL*dataLen;
 fprintf(stderr,"memory %zu free %zu needed %zu host\n",avail,need,size_t(48ULL*V));
 if(need>.95*avail||need+7000000000ULL>avail)return 9;
 OK(cudaMemcpyToSymbol(co,cs,40));OK(cudaMemcpyToSymbol(sn,si,40));OK(cudaMemcpyToSymbol(wave,cell,40));
 int bad=0;OK(cudaMemcpyToSymbol(fault,&bad,4));
 double*a,*p,*S,*src,*out;double2*u,*v;
 OK(cudaMalloc(&a,8ULL*V));OK(cudaMalloc(&p,8ULL*V));
 OK(cudaMalloc(&u,16ULL*V));OK(cudaMalloc(&v,16ULL*V));
 OK(cudaMalloc(&S,8ULL*NS));OK(cudaMalloc(&src,8ULL*NF));
 double*history;OK(cudaMalloc(&history,8ULL*dataLen));
 vector<double> records(size_t(readlen+1)*nrec*chunks);OK(cudaMalloc(&out,records.size()*8));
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
  int id,mode,sign,route;if(scanf("%d%d%d%d",&id,&mode,&sign,&route)!=4)return 1;
  if(k&&mode==1)checkpoint(false);
  inject<<<NB,BS>>>(a,p,u,v,mode,sign,id,route,omega,vg);
  for(int t=0;t<=readlen;t++){
   double e=t%4==1||t%4==2?1+.04*(-.8+.2*log(84.79318771573914)):1.;
   double*now=history+3ull*t*plane;
   slice<<<(3*plane+BS-1)/BS,BS>>>(a,now,sign,e);
   double ep=t%4==2||t%4==3?1+.04*(-.8+.2*log(84.79318771573914)):1.;
   if(sign<0&&t>=2)observe<<<chunks,BS>>>(now-2*plane,out+size_t(t-2)*nrec*chunks,id,p,ep);
   if(t<readlen)step(prep+t);
   if(t%160==0)fprintf(stderr,"evolve %d %d\n",k,t);
  }
  OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return 7;
  if(sign<0){
   OK(cudaMemcpy(records.data(),out,records.size()*8,cudaMemcpyDeviceToHost));
   for(int j=0;j<(readlen-1)*nrec;j++){
    double x=0.;for(int i=0;i<chunks;i++)x+=records[j*chunks+i];
    if(fwrite(&x,8,1,stdout)!=1)return 2;
   }
   fflush(stdout);
  }
  fprintf(stderr,"trial %d %d %d %d\n",id,mode,sign,route);
 }
 free(host);
}
