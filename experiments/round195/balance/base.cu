#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int n=SIDE,H=n/2,M=H+1,V=M*n*(MIRROR?M:n),BS=256,NB=(V+BS-1)/BS,NC=10;
constexpr double K0=.20890894205034952,K=K0/(REF*REF),W5=1+K0-K,C=12*(1+K0),A=84.79318771573914,B=35.209983648649875;
const double U[8]={A,B,-B,-A,-A,-B,B,A};
__constant__ double cell[5],probe[5],co[5],si[5];
__device__ int bad;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"line %d %s\n",__LINE__,cudaGetErrorString(e));exit(2);}}while(0)
__device__ int wrap(int i){return i<0?i+n:i>=n?i-n:i;}
__device__ int cent(int i){return i>n/2?i-n:i;}
__device__ double square(double x){return x*x;}
__device__ int fold(int i){return i<0?-i:i>H?n-i:i;}
__device__ int Wi(int w){return MIRROR?fold(w):wrap(w);}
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
 double s=a[base+alongX(x+1,y,w)]+a[k+M*(wrap(y+1)-y)+unsigned((z+b)%5)*V]+a[i+M*n*(Wi(w+1)-w)]
   +a[base+alongX(x-1,y,w)]+a[k+M*(wrap(y-1)-y)+unsigned((z+5-b)%5)*V]+a[i+M*n*(Wi(w-1)-w)];
 double t=a[base+alongX(x+5,y,w)]+a[i+M*(wrap(y+5)-y)]+a[i+M*n*(Wi(w+5)-w)]
   +a[base+alongX(x-5,y,w)]+a[i+M*(wrap(y-5)-y)]+a[i+M*n*(Wi(w-5)-w)];
 return C*.5*a[i]-K*s-W5*t;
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
  double a=2*M_PI*r*z/5+PULSE*cent(w);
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
__global__ void edgeSecond(double gamma,const double*q,const double*b,const double*delta,double*prod,double*src){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double bi=b[k],db=(1-bi*bi)*sqrt(1-bi*bi),sum=0;
 #pragma unroll 1
 for(int z=0;z<5;z++){
  unsigned i=k+unsigned(z)*V;
  double vi=q[i]-delta[k],t=0,m=0;
  #pragma unroll
  for(int h=0;h<4;h++){
   int hop=BLEND?4:5;int r=h==0?1:h==1?-1:h==2?hop:-hop;
   double weight=BLEND?(h<2?.8*K:.2*K):(h<2?K:W5);
   contribution(q,b,delta,bi,vi,alongX(x+r,y,w),z,weight,t,m);
   contribution(q,b,delta,bi,vi,k+M*(wrap(y+r)-y),(z+50+r*(x%5))%5,weight,t,m);
   contribution(q,b,delta,bi,vi,k+M*n*(Wi(w+r)-w),z,weight,t,m);
  }
  prod[i]=t;sum+=gamma*(t+db*m);
 }
 double ss=bi/sqrt(1-bi*bi);
 src[k]=.2*sum-(SEXTIC?ss*ss*ss*ss*ss/(REF*REF*REF*REF):0.);
}
__global__ void localSum(const double*src,double*part){
 int k=blockIdx.x*BS+threadIdx.x;
 int x=k%M;
 double v=warpSum(k<V?src[k]*(x&&x<H?2.:1.)*(MIRROR&&k/M/n>0&&k/M/n<H?2.:1.):0.);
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
 double g=(src[k]-L<false>(src,x,y,w,0)/C);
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
  if(!isfinite(next)||fabs(next)>REF||fabs(a)>REF||fabs(b)>REF){atomicExch(&bad,1);next=0.;}
  p[i]=next;
 }
}
__global__ void inject(const double*sq,const double*sp,double*q,double*p,int d,int mode,double amp,double re,double im,double width,bool upper,double ca,double sa){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double r=(.2/width)*sqrt(double(radius2(x,y,wrap(w-d))));
 double env=r>=3?0.:exp(-.5*r*r)*amp*probe[x%5]*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
 if(upper&&((x+y+w)&1))env=-env;
 double a=0,b=0;
 for(unsigned z=0;z<5;z++){a+=sq[k+z*V];b+=sp[k+z*V];}
 a*=.2;b*=.2;
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  double f=mode==0?0.:mode==1?sq[i]:mode==2?a:sq[i]-a;
  double g=mode==0?0.:mode==1?sp[i]:mode==2?b:sp[i]-b;
  double c=ca*co[z]-sa*si[z],s=sa*co[z]+ca*si[z];
  q[i]=f+env*c;
  p[i]=g+env*(re*c-im*s);
 }
}
__device__ void harmonic(const double*u,int k,double&x,double&y){
 x=0.;y=0.;
 for(unsigned z=1;z<5;z++){
  double a=.2*(u[k+z*V]-u[k]);
  x+=a*co[z];y-=a*si[z];
 }
}
using Z=double2;
__device__ Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
__device__ Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
__device__ Z operator*(double a,Z b){return {a*b.x,a*b.y};}
__device__ double cross(Z a,Z b){return a.x*b.y-a.y*b.x;}
__device__ double mag(Z a){return a.x*a.x+a.y*a.y;}
__global__ void tag(const double*q,const double*p,Z*a,Z*b,Z*c,double re,double im){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 double x,y,w,h;harmonic(q,k,x,y);harmonic(p,k,w,h);
 a[k]=a[k]+Z{re*x+im*y,re*y-im*x};
 b[k]=b[k]+Z{re*w+im*h,re*h-im*w};
 c[k]=c[k]+Z{re*x-im*y,re*y+im*x};
}
__global__ void measure(const Z*a,const Z*b,const Z*c,const Z*p,const Z*prev,const Z*r,double*partial,int center){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,w=k/M/n;
  int pos=cent(wrap(w-center));
  d[0]=mag(p[k]);d[1]=mag(a[k]-p[k]);d[2]=mag(c[k]-r[k]);d[3]=mag(r[k]);
  d[4]=cross(p[k],prev[k])/.2;d[5]=cross(a[k],b[k])/.2;
  d[6]=d[4]*.2*pos;d[7]=d[5]*.2*pos;
  for(int h=0;h<4;h++){
   int step=h==0?1:h==1?-1:h==2?5:-5;
   int j=k+M*n*(wrap(w+step)-w);
   double t=.1*(h<2?K:W5)*(cent(wrap(wrap(w+step)-center))-pos);
   d[8]+=t*cross(p[k],p[j]);d[9]+=t*cross(a[k],a[j]);
  }
  for(int i=0;i<NC;i++)d[i]*=x&&x<H?2.:1.;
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
double* alloc(size_t count){
 double*p;
 OK(cudaMalloc(&p,count*sizeof(double)));
 return p;
}
Z* zs(){return (Z*)alloc(2*V);}
int main(){
 int T,cases,nphase,harm;double amp,gamma,b,ar,ai,br,bi,ac[5],bc[5],cc[5],ss[5];
 if(scanf("%d%d%d%d%lf%lf%lf%lf%lf%lf%lf",&T,&cases,&nphase,&harm,&amp,&gamma,&b,&ar,&ai,&br,&bi)!=11)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 for(double&x:bc)if(scanf("%lf",&x)!=1)return 1;
 for(int z=0;z<5;z++){cc[z]=cos(2*M_PI*harm*z/5);ss[z]=sin(2*M_PI*harm*z/5);}
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));OK(cudaMemcpyToSymbol(probe,bc,sizeof(bc)));
 OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
 int guard=0;OK(cudaMemcpyToSymbol(bad,&guard,4));
 double *q=alloc(5ULL*V),*p=alloc(5ULL*V),*lap=alloc(5ULL*V),*prod=alloc(5ULL*V);
 double *S=alloc(V),*src=alloc(V),*sq=alloc(5ULL*V),*sp=alloc(5ULL*V);
 double *partial=alloc(NC*NB),*output=alloc(NC),*delta=alloc(V);
 vector<double> host(NC);
 init<<<NB,BS>>>(q,p,1,amp,12.,ar,ai,true);
 auto advance=[&](int t){
  edgeFirst<<<NB,BS>>>(q,lap,S,delta);
  edgeSecond<<<NB,BS>>>(gamma,q,S,delta,prod,src);
  nonlinear<<<NB,BS>>>(q,p,lap,S,prod,src,U[t%8],-.8+.2*log(fabs(U[t%8])),gamma);
  swap(q,p);
  if((t+1)%8==0){
   OK(cudaMemcpyFromSymbol(&guard,bad,4));
   if(guard){fprintf(stderr,"excursion by step %d\n",t+1);exit(7);}
  }
 };
 for(int t=0;t<T;t++)advance(t);
 swap(q,sq);swap(p,sp);
 Z*a=zs(),*y=zs(),*c=zs(),*f=zs(),*g=zs(),*h=zs();
 for(int i=0;i<cases;i++){
  int d;if(scanf("%d",&d)!=1)return 1;
  for(Z*v:{a,y,c,f,g,h})OK(cudaMemset(v,0,16ULL*V));
  for(int active=0;active<2;active++)for(int j=0;j<nphase;j++){
   double phase=2*M_PI*j/nphase,x=cos(phase),z=sin(phase);
   inject<<<NB,BS>>>(sq,sp,q,p,d,active,b,br,bi,5.,false,x,z);
   for(int t=T;t<T+40;t++)advance(t);
   tag<<<NB,BS>>>(q,p,active?a:f,active?y:g,active?c:h,2*x/nphase,2*z/nphase);
  }
  measure<<<NB,BS>>>(a,y,c,f,g,h,partial,d);
  reduce<<<NC,BS>>>(partial,output);
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"trial %d nphase %d harm %d gamma %.12g\n",d,nphase,harm,gamma);
 }
}
