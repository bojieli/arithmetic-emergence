#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int n=SIDE,H=n/2,M=H+1,V=M*n*M,BS=256,NB=(V+BS-1)/BS,R=406,NC=11;
constexpr double K=.20890894205034952,C=12*(1+K),A=84.79318771573914,B=35.209983648649875;
const double U[8]={A,B,-B,-A,-A,-B,B,A};
__constant__ double cell[5];
__device__ int bad;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"line %d %s\n",__LINE__,cudaGetErrorString(e));exit(2);}}while(0)
__device__ int wrap(int i){return i<0?i+n:i>=n?i-n:i;}
__device__ int cent(int i){return i>n/2?i-n:i;}
__device__ double square(double x){return x*x;}
__device__ int fold(int i){return i<0?-i:i>H?n-i:i;}
__device__ int mirrorY(int y){return y==0?0:n-y;}
__device__ int spatial(int x,int y,int w){
 x=wrap(x);w=wrap(w);
 if(x>H){x=fold(x);y=-y;}
 return x+M*(wrap(y)+n*fold(w));
}
__device__ int alongX(int x,int y,int w){
 if(x<0||x>H){x=fold(x);y=mirrorY(y);}
 return x+M*(y+n*w);
}
__device__ int radius2(int x,int y,int w){
 x=cent(x);y=cent(y);w=cent(w);
 return x*x+y*y+w*w;
}
template<bool multi>
__device__ double L(const double* a,int x,int y,int w,int z){
 int k=x+M*(y+n*w);
 unsigned base=unsigned(z)*V,i=base+k;
 int b=multi?x%5:0;
 double s=a[base+alongX(x+1,y,w)]+a[k+M*(wrap(y+1)-y)+unsigned((z+b)%5)*V]+a[i+M*n*(fold(w+1)-w)]
   +a[base+alongX(x-1,y,w)]+a[k+M*(wrap(y-1)-y)+unsigned((z+5-b)%5)*V]+a[i+M*n*(fold(w-1)-w)];
 double t=a[base+alongX(x+5,y,w)]+a[i+M*(wrap(y+5)-y)]+a[i+M*n*(fold(w+5)-w)]
   +a[base+alongX(x-5,y,w)]+a[i+M*(wrap(y-5)-y)]+a[i+M*n*(fold(w-5)-w)];
 return C*.5*a[i]-K*s-t;
}
__global__ void init(double*q,double*p,double*phi,double*old,int r,double amp,double width,double re,double im,bool taper){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double d=.2*sqrt(double(radius2(x,y,w)))/width;
 double env=exp(-.5*d*d)*amp*cell[x%5];
 if(taper&&d>2.5)env*=d>=3?0.:.5+.5*cos(2*M_PI*(d-2.5));
 if(r<0){
  r=-r;if((x+y+w)&1)env=-env;
 }
 for(unsigned z=0;z<5;z++){
  double a=2*M_PI*r*z/5;
  q[k+z*V]=env*cos(a);p[k+z*V]=env*(re*cos(a)-im*sin(a));
 }
 phi[k]=old[k]=0.;
}
template<int mode>
__global__ void prep(const double*q,double*lap,double*S,double*prod,double*src){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double mu=0,ml=0,v[5],l[5];
 #pragma unroll
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  v[z]=q[i];mu+=v[z];
  l[z]=L<true>(q,x,y,w,z);ml+=l[z];lap[i]=l[z];
 }
 mu*=.2;ml*=.2;
 double s=mu-ml/C,h=0;
 #pragma unroll
 for(unsigned z=0;z<5;z++){
  h+=(v[z]-mu)*(l[z]-ml);
  if(mode==2)prod[k+z*V]=s*(v[z]-mu);
 }
 S[k]=s;src[k]=.2*h;
}
__device__ double warpSum(double x){
 for(int k=16;k;k/=2)x+=__shfl_down_sync(0xffffffff,x,k);
 return x;
}
template<int mode>
__global__ void step(const double*q,double*p,const double*lap,const double*S,const double*prod,const double*src,
                     const double*phi,double*old,double*signal,double*partial,double bg,double fp,int cut2){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  double u=(x+y+w)&1?-bg:bg;
  double g=mode==1?0:.001*(src[k]-L<false>(src,x,y,w,0)/C);
  double back[5],mb=0;
  #pragma unroll
  for(unsigned z=0;z<5;z++){
   back[z]=mode==2?S[k]*lap[k+z*V]+L<true>(prod,x,y,w,z):0.;
   mb+=back[z];
  }
  mb*=.2;
  double sq=0,mu=0,v2=0,mv=0,mn=0;
  #pragma unroll
  for(unsigned z=0;z<5;z++){
   unsigned i=k+z*V;
   double a=q[i],b=p[i];
   double rem=mode==0?0.:.2*((u+a)*log1p(a/u)-a);
   double next=2*a-b+.04*(-lap[i]+fp*a+rem+(mode==2?g+.001*(back[z]-mb):0.));
   double v=(next-b)/.4;
   if(!isfinite(next)||fabs(next)>2.||fabs(a)>2.||fabs(b)>2.){atomicExch(&bad,1);next=0.;}
   p[i]=next;
   sq+=a*a;mu+=a;v2+=v*v;mv+=v;mn+=next;
   d[6]+=a*lap[i];d[7]+=rem;d[8]+=a*a;
  }
  if(mode==0){
   old[k]=2*phi[k]-old[k]+.04*(-L<false>(phi,x,y,w,0)+fp*phi[k]+g);
   signal[k]=old[k];
  }else signal[k]=mn*.2;
  double w2=sq-.2*mu*mu;
  int r2=radius2(x,y,w);
  d[0]=w2;d[1]=src[k]*5;d[2]=v2-.2*mv*mv;d[3]=.04*r2*w2;d[4]=r2<=cut2?w2:0.;
  d[5]=mode==0?5*phi[k]:mu;
  d[9]=mode==0?5*old[k]:mn;
  d[10]=5*g;
  int weight=(x==0||x==H?1:2)*(w==0||w==H?1:2);
  for(int c=0;c<NC;c++)d[c]*=weight;
 }
 __shared__ double tmp[NC][BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 #pragma unroll
 for(int c=0;c<NC;c++){
  double val=warpSum(d[c]);
  if(lane==0)tmp[c][warp]=val;
 }
 __syncthreads();
 if(!warp){
  #pragma unroll
  for(int c=0;c<NC;c++){
   double v=warpSum(lane<BS/32?tmp[c][lane]:0.);
   if(!lane)partial[c*NB+blockIdx.x]=v;
  }
 }
}
__global__ void reduce(const double*partial,double*out){
 int c=blockIdx.x;double v=0;
 for(int i=threadIdx.x;i<NB;i+=BS)v+=partial[c*NB+i];
 v=warpSum(v);
 __shared__ double s[BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 if(!lane)s[warp]=v;
 __syncthreads();
 if(!warp){v=warpSum(lane<BS/32?s[lane]:0.);if(!lane)out[c]=v;}
}
__global__ void observe(const double*signal,double*out){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=6*R)return;
 int j=k/R,r=k%R*(j%2==0?1:-1);
 int x=j<2?r:0,y=j==2||j==3?r:0,w=j>3?r:0;
 double s=0;
 for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++)for(int dw=-1;dw<=1;dw++)
  s+=(dx?1:2)*(dy?1:2)*(dw?1:2)*signal[spatial(x+dx,y+dy,w+dw)];
 out[k]=s/64.;
}
constexpr int stride=NC+6*R;
double* alloc(size_t count){
 double*p;
 OK(cudaMalloc(&p,count*sizeof(double)));
 return p;
}
int main(){
 int r,T,taper,cut;
 double amp,width,re,im,cellHost[5];
 if(scanf("%d%d%d%d%lf%lf%lf%lf",&r,&T,&taper,&cut,&amp,&width,&re,&im)!=8)return 1;
 for(double&v:cellHost)if(scanf("%lf",&v)!=1)return 1;
 OK(cudaMemcpyToSymbol(cell,cellHost,sizeof(cellHost)));
 double *q=alloc(5ULL*V),*p=alloc(5ULL*V),*lap=alloc(5ULL*V),*prod=alloc(5ULL*V);
 double *S=alloc(V),*src=alloc(V),*phi=alloc(V),*old=alloc(V),*signal=alloc(V),*partial=alloc(NC*NB),*output=alloc(stride*T);
 vector<double> host(stride*T);
 int guard=0;OK(cudaMemcpyToSymbol(bad,&guard,4));
 for(int mode=0;mode<(T==8?1:3);mode++){
  init<<<NB,BS>>>(q,p,phi,old,r,amp,width,re,im,taper);
  for(int k=0;k<T;k++){
   double bg=U[k%8],fp=-.8+.2*log(fabs(bg));
   double *out=output+stride*k;
   #define CALL(m) prep<m><<<NB,BS>>>(q,lap,S,prod,src);step<m><<<NB,BS>>>(q,p,lap,S,prod,src,phi,old,signal,partial,bg,fp,cut*cut)
   if(mode==0){CALL(0);}else if(mode==1){CALL(1);}else{CALL(2);}
   reduce<<<NC,BS>>>(partial,out);
   observe<<<(6*R+BS-1)/BS,BS>>>(signal,out+NC);
   swap(q,p);swap(phi,old);
   if((k+1)%8==0){
    OK(cudaMemcpyFromSymbol(&guard,bad,4));
    if(guard){fprintf(stderr,"excursion %d by step %d\n",mode,k+1);return 7;}
   }
   if(k%40==0){OK(cudaDeviceSynchronize());fprintf(stderr,"step %d %d\n",mode,k);}
  }
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x)){fprintf(stderr,"nonfinite\n");return 4;}
  fwrite(host.data(),8,host.size(),stdout);
  fflush(stdout);
 }
}
