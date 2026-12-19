#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int n=SIDE,H=n/2,M=H+1,V=M*n*n,BS=256,NB=(V+BS-1)/BS,MB=(151*151*151+BS-1)/BS,NC=11;
constexpr double K=.20890894205034952,C=12*(1+K),A=84.79318771573914,B=35.209983648649875;
const double U[8]={A,B,-B,-A,-A,-B,B,A};
__constant__ double cell[5],probe[5],co[5],si[5];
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
 return x+M*(wrap(y)+n*wrap(w));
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
  back[z]=S[k]*lap[k+z*V]+L<true>(prod,x,y,w,z);
  mb+=back[z];
 }
 mb*=.2;
 #pragma unroll
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  double a=q[i],b=p[i];
  double rem=.2*((u+a)*log1p(a/u)-a);
  double next=2*a-b+.04*(-lap[i]+fp*a+rem+g+gamma*(back[z]-mb));
  if(!isfinite(next)||fabs(next)>2.||fabs(a)>2.||fabs(b)>2.){atomicExch(&bad,1);next=0.;}
  p[i]=next;
 }
}
__global__ void inject(const double*sq,const double*sp,double*q,double*p,int d,int mode,double amp,double re,double im){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double r=.04*sqrt(double(radius2(x,y,wrap(w-d))));
 double env=r>=3?0.:exp(-.5*r*r)*amp*probe[x%5]*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
 double a=0,b=0;
 for(unsigned z=0;z<5;z++){a+=sq[k+z*V];b+=sp[k+z*V];}
 a*=.2;b*=.2;
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  double f=mode==0?0.:mode==1?sq[i]:mode==2?a:sq[i]-a;
  double g=mode==0?0.:mode==1?sp[i]:mode==2?b:sp[i]-b;
  q[i]=f+env*co[z];
  p[i]=g+env*(re*co[z]-im*si[z]);
 }
}
__global__ void measure(const double*q,double*partial,int center){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<151*151*151){
  int x=k%151-75,y=k/151%151-75,w=k/(151*151)-75;
  int z2=x*x+y*y;
  if(z2+w*w<=75*75){
   int j=spatial(x,y,center+w);
   double a=0,b=0,m=0;
   for(unsigned z=0;z<5;z++){
    double v=q[j+z*V];
    a+=v*co[z];b-=v*si[z];m+=v;
   }
   d[0]=.04*(a*a+b*b);
   d[1]=d[0]*.2*w;
   for(int i=0;i<3;i++){
    int v=w-10*(i-1);
    if(z2+v*v<=25){
     double c=.2*probe[(x+1000)%5];
     d[2+3*i]=a*c;d[3+3*i]=b*c;d[4+3*i]=m*.2/515;
    }
   }
  }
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
   if(!lane)partial[c*MB+blockIdx.x]=v;
  }
 }
}
__global__ void reduce(const double*partial,double*out){
 int c=blockIdx.x;double v=0;
 for(int i=threadIdx.x;i<MB;i+=BS)v+=partial[c*MB+i];
 v=warpSum(v);
 __shared__ double s[BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 if(!lane)s[warp]=v;
 __syncthreads();
 if(!warp){v=warpSum(lane<BS/32?s[lane]:0.);if(!lane)out[c]=v;}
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
 double *partial=alloc(NC*MB),*output=alloc(41*NC);
 vector<double> host(41*NC);
 init<<<NB,BS>>>(q,p,-1,amp,7.5,ar,ai,true);
 auto advance=[&](int t){
  prep<2><<<NB,BS>>>(q,lap,S,prod,src);
  nonlinear<<<NB,BS>>>(q,p,lap,S,prod,src,U[t%8],-.8+.2*log(fabs(U[t%8])),gamma);
  swap(q,p);
  if((t+1)%8==0){
   OK(cudaMemcpyFromSymbol(&guard,bad,4));
   if(guard){fprintf(stderr,"excursion by step %d\n",t+1);exit(7);}
  }
 };
 for(int t=0;t<T;t++){advance(t);if(t%80==0)fprintf(stderr,"prep %d\n",t);}
 swap(q,sq);swap(p,sp);
 for(int i=0;i<cases;i++){
  int center,mode,sign;
  if(scanf("%d%d%d",&center,&mode,&sign)!=3)return 1;
  inject<<<NB,BS>>>(sq,sp,q,p,center,mode,sign*b,br,bi);
  for(int k=0;k<=40;k++){
   measure<<<MB,BS>>>(q,partial,center);
   reduce<<<NC,BS>>>(partial,output+k*NC);
   if(k<40)advance(T+k);
  }
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"trial %d %d %d\n",center,mode,sign);
 }
}
