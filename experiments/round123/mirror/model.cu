#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int n=SIDE,M=n,V=M*n*n,BS=256,NB=(V+BS-1)/BS;
constexpr double K=.20890894205034952,C=12*(1+K),A=84.79318771573914,B=35.209983648649875;
const double U[8]={A,B,-B,-A,-A,-B,B,A};
__constant__ double cell[5],probe[5],co[5],si[5];
__device__ int bad;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"line %d %s\n",__LINE__,cudaGetErrorString(e));exit(2);}}while(0)
__device__ int wrap(int i){return i<0?i+n:i>=n?i-n:i;}
__device__ int cent(int i){return i>n/2?i-n:i;}
__device__ double square(double x){return x*x;}
__device__ int alongX(int x,int y,int w){return wrap(x)+n*(y+n*w);}
__device__ int radius2(int x,int y,int w){
 x=cent(x);y=cent(y);w=cent(w);
 return x*x+y*y+w*w;
}
template<bool multi>
__device__ double L(const double* a,int x,int y,int w,int z){
 int k=x+M*(y+n*w);
 unsigned base=unsigned(z)*V,i=base+k;
 int b=multi?x%5:0;
 double s=a[base+alongX(x+1,y,w)]+a[k+M*(wrap(y+1)-y)+unsigned((z+b)%5)*V]+a[i+M*n*(wrap(w+1)-w)]
   +a[base+alongX(x-1,y,w)]+a[k+M*(wrap(y-1)-y)+unsigned((z+5-b)%5)*V]+a[i+M*n*(wrap(w-1)-w)];
 double t=a[base+alongX(x+5,y,w)]+a[i+M*(wrap(y+5)-y)]+a[i+M*n*(wrap(w+5)-w)]
   +a[base+alongX(x-5,y,w)]+a[i+M*(wrap(y-5)-y)]+a[i+M*n*(wrap(w-5)-w)];
 return C*.5*a[i]-K*s-t;
}
__global__ void init(double*q,double*p,int r,double amp,double width,double re,double im,bool taper){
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
__global__ void edgeFirst(const double*q,double*lap,double*b,double*delta){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double sum=0,l=0;
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  sum+=q[i];lap[i]=L<true>(q,x,y,w,z);l+=lap[i];
 }
 delta[k]=.2*l/C;
 double s=.2*sum-delta[k];
 b[k]=s/sqrt(1+s*s);
}
__device__ void contribution(const double*q,const double*b,const double*delta,double bi,double vi,int j,unsigned z,
                             double weight,double& t,double& m){
 double diff=vi-(q[j+z*V]-delta[j]);
 t+=weight*(bi+b[j])*diff;
 m+=.5*weight*diff*diff;
}
__global__ void edgeSecond(const double*q,const double*b,const double*delta,double*prod,double*src){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double bi=b[k],db=(1-bi*bi)*sqrt(1-bi*bi),sum=0;
 #pragma unroll 1
 for(int z=0;z<5;z++){
  unsigned i=k+unsigned(z)*V;
  double vi=q[i]-delta[k],t=0,m=0;
  #pragma unroll
  for(int h=0;h<4;h++){
   int r=h==0?1:h==1?-1:h==2?5:-5;
   double weight=h<2?K:1.;
   contribution(q,b,delta,bi,vi,alongX(x+r,y,w),z,weight,t,m);
   contribution(q,b,delta,bi,vi,k+M*(wrap(y+r)-y),(z+50+r*(x%5))%5,weight,t,m);
   contribution(q,b,delta,bi,vi,k+M*n*(wrap(w+r)-w),z,weight,t,m);
  }
  prod[i]=t;sum+=t+db*m;
 }
 src[k]=.2*sum;
}
__global__ void localSum(const double*src,double*part){
 int k=blockIdx.x*BS+threadIdx.x;
 double v=warpSum(k<V?src[k]:0.);
 __shared__ double a[BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 if(!lane)a[warp]=v;
 __syncthreads();
 if(!warp){v=warpSum(lane<BS/32?a[lane]:0.);if(!lane)part[blockIdx.x]=v;}
}
__global__ void totalSum(const double*part,double*out){
 double v=0;
 for(int i=threadIdx.x;i<NB;i+=BS)v+=part[i];
 v=warpSum(v);
 __shared__ double a[BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 if(!lane)a[warp]=v;
 __syncthreads();
 if(!warp){v=warpSum(lane<BS/32?a[lane]:0.);if(!lane)*out=v;}
}

__global__ void nonlinear(const double*q,double*p,const double*lap,const double*S,const double*prod,const double*src,
                     double bg,double fp,double gamma){
 int k=blockIdx.x*BS+threadIdx.x;
 if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double u=(x+y+w)&1?-bg:bg;
 double g=gamma*(src[k]-L<false>(src,x,y,w,0)/C);
 double back[5],mb=0;
 #pragma unroll
 for(unsigned z=0;z<5;z++){
  back[z]=RULE==0?S[k]*lap[k+z*V]+L<true>(prod,x,y,w,z):prod[k+z*V];
  mb+=back[z];
 }
 mb*=.2;
 #pragma unroll
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  double a=q[i],b=p[i];
  double rem=RULE==2?0.:.2*((u+a)*log1p(a/u)-a);
  double next=2*a-b+.04*(-lap[i]+fp*a+rem+g+gamma*(back[z]-mb));
  if(!isfinite(next)||fabs(next)>1.||fabs(a)>1.||fabs(b)>1.){atomicExch(&bad,1);next=0.;}
  p[i]=next;
 }
}
__device__ void position(int i,int&x,int&y,int&w){
 int s=(i&2)?-1:1;
 x=s*(i<4?120:100);
 y=s*(i<4?0:200);
 w=(i&1)?-110:110;
}
__global__ void inject(const double*sq,const double*sp,double*q,double*p,int mode,int mask,double amp,double re,double im,int pattern){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%n,y=k/n%n,w=k/n/n;
 double ec=0,es=0;
 for(int i=0;i<8;i++)if(mask&(1<<i)){
  int xx,yy,ww;position(i,xx,yy,ww);
  int r2=radius2(wrap(x-xx),wrap(y-yy),wrap(w-ww));
  if(r2<75*75){
   double r=.04*sqrt(double(r2));
   double env=exp(-.5*r*r)*amp*probe[x%5]*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
   double theta=pattern==1?0.:(i%4)*(M_PI/2)+(pattern==2?M_PI/4:0.);
   ec=env*cos(theta);es=env*sin(theta);
  }
 }
 double a=0,b=0;
 for(unsigned z=0;z<5;z++){a+=sq[k+z*V];b+=sp[k+z*V];}
 a*=.2;b*=.2;
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  double f=mode==0?0.:mode==1?sq[i]:mode==2?a:sq[i]-a;
  double g=mode==0?0.:mode==1?sp[i]:mode==2?b:sp[i]-b;
  double c=ec*co[z]-es*si[z],s=ec*si[z]+es*co[z];
  q[i]=f+c;p[i]=g+re*c-im*s;
 }
}
__device__ double sample(double v,int j){
 if(!j)return v;
 double s=j==1?16777216.:j==2?268435456.:4294967296.;
 return nearbyint(v*s)/s;
}
__global__ void measure(const double*q,double*out,double bg){
 int xx,yy,ww;position(blockIdx.x,xx,yy,ww);
 double value[8]={};
 for(int k=threadIdx.x;k<1331;k+=BS){
  int dx=k%11-5,dy=k/11%11-5,dw=k/121-5;
  if(dx*dx+dy*dy+dw*dw>25)continue;
  int x=wrap(xx+dx),y=wrap(yy+dy),w=wrap(ww+dw),i=x+n*(y+n*w);
  double u=(x+y+w)&1?-bg:bg;
  for(int s=0;s<4;s++){
   double base=sample(q[i]+(s?u:0.),s);
   for(unsigned z=1;z<5;z++){
    double v=(sample(q[i+z*V]+(s?u:0.),s)-base)*.2*probe[x%5];
    value[2*s]+=v*co[z];value[2*s+1]-=v*si[z];
   }
  }
 }
 __shared__ double tmp[8][BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 for(int c=0;c<8;c++){
  double x=warpSum(value[c]);
  if(!lane)tmp[c][warp]=x;
 }
 __syncthreads();
 if(!warp)for(int c=0;c<8;c++){
  double x=warpSum(lane<BS/32?tmp[c][lane]:0.);
  if(!lane)out[8*blockIdx.x+c]=x;
 }
}
double* alloc(size_t count){
 double*p;
 OK(cudaMalloc(&p,count*sizeof(double)));
 return p;
}
int main(){
 int T,cases;double amp,gamma,b,ar,ai,br,bi,ac[5],bc[5],cc[5],ss[5];
 if(scanf("%d%d%lf%lf%lf%lf%lf%lf%lf",&T,&cases,&amp,&gamma,&b,&ar,&ai,&br,&bi)!=9)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 for(double&x:bc)if(scanf("%lf",&x)!=1)return 1;
 for(int z=0;z<5;z++){cc[z]=cos(4*M_PI*z/5);ss[z]=sin(4*M_PI*z/5);}
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));OK(cudaMemcpyToSymbol(probe,bc,sizeof(bc)));
 OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
 int guard=0;OK(cudaMemcpyToSymbol(bad,&guard,4));
 double *q=alloc(5ULL*V),*p=alloc(5ULL*V),*lap=alloc(5ULL*V),*prod=alloc(5ULL*V);
 double *S=alloc(V),*src=alloc(V),*sq=alloc(5ULL*V),*sp=alloc(5ULL*V);
 double *output=alloc(41*64);
 vector<double> host(41*64);
 init<<<NB,BS>>>(q,p,-1,amp,7.5,ar,ai,true);
 double *delta=alloc(V),*part=alloc(NB),*sums=alloc(T);
 auto advance=[&](int t){
  if(RULE==0){prep<2><<<NB,BS>>>(q,lap,S,prod,src);}
  else{
   edgeFirst<<<NB,BS>>>(q,lap,S,delta);
   edgeSecond<<<NB,BS>>>(q,S,delta,prod,src);
  }
  if(t<T){
   localSum<<<NB,BS>>>(src,part);
   totalSum<<<1,BS>>>(part,sums+t);
  }
  nonlinear<<<NB,BS>>>(q,p,lap,S,prod,src,U[t%8],-.8+.2*log(fabs(U[t%8])),gamma);
  swap(q,p);
  if((t+1)%8==0){
   OK(cudaMemcpyFromSymbol(&guard,bad,4));
   if(guard){fprintf(stderr,"excursion by step %d\n",t+1);exit(7);}
  }
 };
 for(int t=0;t<T;t++){advance(t);if(t%80==0)fprintf(stderr,"prep %d\n",t);}
 vector<double> norm(T);
 OK(cudaMemcpy(norm.data(),sums,T*8,cudaMemcpyDeviceToHost));
 for(int i=0;i<T;i++)fprintf(stderr,"strength %d %.17g\n",i,norm[i]);
 swap(q,sq);swap(p,sp);
 for(int i=0;i<cases;i++){
  int mode,mask,pattern;double scale;
  if(scanf("%d%d%d%lf",&mode,&mask,&pattern,&scale)!=4)return 1;
  inject<<<NB,BS>>>(sq,sp,q,p,mode,mask,b*scale,br,bi,pattern);
  for(int k=0;k<=40;k++){
   measure<<<8,BS>>>(q,output+k*64,U[(T+k)%8]);
   if(k<40)advance(T+k);
  }
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"trial %d %d %d %g\n",mode,mask,pattern,scale);
 }
}
