#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
constexpr int n=SIDE,M=n,V=M*n*n,BS=256,NB=(V+BS-1)/BS,d=REF,prep=280*d,readlen=20*d,nrec=3*n+42*(n/5),tail=21*25*4;
static_assert(n%10==0&&M*1LL*n*n<2147483000LL);
constexpr double K0=.20890894205034952,K=K0/(d*d),H=1+K0-K,C=12*(1+K0),gamma0=.032;
#define OK(f) do{cudaError_t er=f;if(er){fprintf(stderr,"CUDA %d: %s\n",__LINE__,cudaGetErrorString(er));exit(1);}}while(0)
__constant__ double wave[5],co[5],sn[5];
__device__ int fault;
__device__ int wrap(int i){return i<0?i+n:i>=n?i-n:i;}
__device__ int center(int i){return i>n/2?i-n:i;}
__device__ int point(int x,int y,int w){
 x=wrap(x);

 return x+M*(wrap(y)+n*wrap(w));
}
__device__ int neighbor(int i,int x,int y,int w,int axis,int h){
 return axis==0?point(x+h,y,w):axis==1?i+M*(wrap(y+h)-y):i+M*n*(wrap(w+h)-w);
}
__device__ double envelope(double r){
 return r>=3?0.:exp(-.5*r*r)*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
}
__global__ void source(double*a,double*p,double2*u,double2*v,double re,double im){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int x=i%M,y=center(i/M%n),w=center(i/M/n);
 double z=.05*wave[x%5]*envelope(sqrt(double(x*x+y*y+w*w))/(60*d));
 a[i]=p[i]=0.;u[i]=make_double2(z,0);v[i]=make_double2(z*re,z*im);
}


__global__ void insert(double*a,double*p,double2*u,double2*v,int mode,int j,double re,double im){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int x=i%n,y=i/n%n;
 double z=.125*wave[(x+j)%5];
 double h=z*co[(j*y)%5],g=z*sn[(j*y)%5];
 u[i]=make_double2(h,g);v[i]=make_double2(re*h-im*g,im*h+re*g);
 if(mode==0){a[i]=p[i]=0.;}
}
__device__ double lap(const double*a,int i,int x,int y,int w){
 double s=0.,t=0.;
 #pragma unroll
 for(int axis=0;axis<3;axis++){
  s+=a[neighbor(i,x,y,w,axis,1)]+a[neighbor(i,x,y,w,axis,-1)];
  t+=a[neighbor(i,x,y,w,axis,5)]+a[neighbor(i,x,y,w,axis,-5)];
 }
 return C*.5*a[i]-K*s-H*t;
}
__global__ void filtered(const double*a,double*S){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 S[i]=a[i]-lap(a,i,i%M,i/M%n,i/M/n)/C;
}
__global__ void matter(const double*S,const double2*u,double2*v,double*src,double f,bool probe){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int x=i%M,y=i/M%n,w=i/M/n;
 double z=S[i],inv=rsqrt(1.+z*z),b=z*inv;
 double2 q=u[i],p=v[i];
 double rx=0,ry=0,tx=0,ty=0,F=0,E=0;
 #pragma unroll 1
 for(int k=0;k<4;k++){
  int j=k==0?1:k==1?-1:k==2?4:-4;
  double weight=k<2?.8*K:.2*K;
  #pragma unroll
  for(int axis=0;axis<3;axis++){
   int l=neighbor(i,x,y,w,axis,j);
   double a=S[l];double2 r=u[l];
   if(axis==1){
    double cs=co[x%5],si=(k==0||k==3?1.:-1.)*sn[x%5];
    r=make_double2(r.x*cs-r.y*si,r.y*cs+r.x*si);
   }
   double mu=weight*(b+a*rsqrt(1.+a*a));
   double dx=q.x-r.x,dy=q.y-r.y,dz=z-a;
   if(k<2){rx+=K*dx;ry+=K*dy;}
   tx+=mu*dx;ty+=mu*dy;F+=mu*dz;
   E+=.5*weight*(dz*dz+(probe?0.:.5*(dx*dx+dy*dy)));
  }
 }
 #pragma unroll
 for(int axis=0;axis<3;axis++){
  double2 r=u[neighbor(i,x,y,w,axis,5)],s=u[neighbor(i,x,y,w,axis,-5)];
  rx+=H*(2*q.x-r.x-s.x);ry+=H*(2*q.y-r.y-s.y);
 }
 src[i]=gamma0*(F+inv*inv*inv*E)-z*z*z*z*z/(d*d*d*d);
 double a=2*q.x-p.x+.04*(f*q.x-rx+gamma0*tx),g=2*q.y-p.y+.04*(f*q.y-ry+gamma0*ty);
 if(!isfinite(a)||!isfinite(g)||a*a+g*g>1.)atomicExch(&fault,1);
 v[i]=make_double2(a,g);
}
__global__ void neutral(const double*a,double*p,const double*src,double f){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int x=i%M,y=i/M%n,w=i/M/n;
 double u=2*a[i]-p[i]+.04*(f*a[i]-lap(a,i,x,y,w)+src[i]-lap(src,i,x,y,w)/C);
 if(!isfinite(u)||fabs(u)>1.)atomicExch(&fault,1);
 p[i]=u;
}


__device__ int Xpos(int j){return j==0?0:j==1?50*d:55*d;}
__device__ int Ypos(int j){return j==2?-35*d:0;}
__global__ void profile(const double*S,double*out){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=nrec)return;
 int line=i<3*n?i/n:(i-3*n)/(n/5)/7%3;
 int x=Xpos(line),y=Ypos(line),w=i%n;
 if(i>=3*n){
  int j=(i-3*n)/(n/5);w=(j%7)*30*d;
  int off=center((i%(n/5))*5);
  if(j<21)x+=off;else y+=off;
 }
 double z=0;
 for(int a=-2;a<=2;a++)for(int b=-2;b<=2;b++){
  double h=S[point(x+a,y+b,w)];
  z+=gamma0*h*rsqrt(1.+h*h);
 }
 out[i]=z/25.;
}
__global__ void sample(const double2*u,const double2*v,double*out){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=21*25)return;
 int r=i/25/7,s=i/25%7;
 int k=point(Xpos(r)+i%5-2,Ypos(r)+i/5%5-2,s*30*d);
 out[i*4]=u[k].x;out[i*4+1]=u[k].y;out[i*4+2]=v[k].x;out[i*4+3]=v[k].y;
}
int main(){
 int cases;double re,im,cell[5],cs[5],si[5];
 if(scanf("%d%lf%lf",&cases,&re,&im)!=3)return 1;
 for(int k=0;k<5;k++){if(scanf("%lf",cell+k)!=1)return 1;cs[k]=cos(2*M_PI*k/5);si[k]=sin(2*M_PI*k/5);}
 size_t avail,total;
 OK(cudaMemGetInfo(&avail,&total));
 size_t need=64ULL*V+(readlen+1)*nrec*8ULL;
 fprintf(stderr,"memory %zu free %zu needed %zu host\n",avail,need,size_t(16ULL*V));
 if(need>.94*avail)return 9;
 OK(cudaMemcpyToSymbol(co,cs,40));OK(cudaMemcpyToSymbol(sn,si,40));OK(cudaMemcpyToSymbol(wave,cell,40));
 int bad=0;OK(cudaMemcpyToSymbol(fault,&bad,4));
 double*a,*p,*S,*src,*out;double2*u,*v;
 OK(cudaMalloc(&a,8ULL*V));OK(cudaMalloc(&p,8ULL*V));
 OK(cudaMalloc(&u,16ULL*V));OK(cudaMalloc(&v,16ULL*V));
 OK(cudaMalloc(&S,8ULL*V));OK(cudaMalloc(&src,8ULL*V));
 vector<double> records((readlen+1)*nrec);OK(cudaMalloc(&out,records.size()*8));
 source<<<NB,BS>>>(a,p,u,v,re,im);
 auto step=[&](int t){
  double f=-.8+.2*log(t%4==1||t%4==2?35.209983648649875:84.79318771573914);
  filtered<<<NB,BS>>>(a,S);matter<<<NB,BS>>>(S,u,v,src,f,t>=prep);neutral<<<NB,BS>>>(a,p,src,f);
  swap(a,p);swap(u,v);
  if(t%32==31){
   OK(cudaMemcpyFromSymbol(&bad,fault,4));
   if(bad){fprintf(stderr,"excursion at %d\n",t);exit(7);}
  }
 };
 for(int t=0;t<prep;t++){step(t);if(t%80==0)fprintf(stderr,"prep %d\n",t);}
 double*host=(double*)malloc(16ULL*V);
 if(!host)return 8;
 auto checkpoint=[&](bool save){
  auto copy=[&](void*x,size_t offset,size_t size){
   double*b=host+offset*V;
   if(save){OK(cudaMemcpy(b,x,size*V*8,cudaMemcpyDeviceToHost));}
   else{OK(cudaMemcpy(x,b,size*V*8,cudaMemcpyHostToDevice));}
  };
  copy(a,0,1);copy(p,1,1);
 };
 checkpoint(true);
 for(int k=0;k<cases;k++){
  int mode,sign,j;if(scanf("%d%d%d%lf%lf",&mode,&sign,&j,&re,&im)!=5)return 1;
  for(int h=0;h<5;h++)if(scanf("%lf",cell+h)!=1)return 1;
  OK(cudaMemcpyToSymbol(wave,cell,40));
  if(k&&mode)checkpoint(false);
  for(int j=0;j<5;j++){cs[j]=cos(2*M_PI*j*sign/5);si[j]=sin(2*M_PI*j*sign/5);}
  OK(cudaMemcpyToSymbol(co,cs,40));OK(cudaMemcpyToSymbol(sn,si,40));
  insert<<<NB,BS>>>(a,p,u,v,mode,j,re,im);
  for(int t=0;t<readlen;t++){
   step(prep+t);
   if(k==0)profile<<<(nrec+BS-1)/BS,BS>>>(S,out+t*nrec);
   if(t%160==0)fprintf(stderr,"evolve %d %d\n",k,t);
  }
  int cursor=k==0?readlen*nrec:0;
  sample<<<3,BS>>>(u,v,out+cursor);
  OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return 7;
  OK(cudaMemcpy(records.data(),out,(cursor+tail)*8,cudaMemcpyDeviceToHost));
  if(fwrite(records.data(),8,cursor+tail,stdout)!=cursor+tail)return 2;fflush(stdout);
  fprintf(stderr,"trial %d %d %d\n",mode,sign,j);
 }
 free(host);
}
