#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int n=SIDE,H=n/2,M=H+1,V=M*n*(MIRROR?M:n),BS=256,NB=(V+BS-1)/BS,NC=12;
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
__global__ void inject(const double*sq,const double*sp,double*q,double*p,int d,int mode,double amp,double re,double im,double width,bool upper,double momentum0,const double2*waveq,const double2*wavep){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double r=(.2/width)*sqrt(double(radius2(x,y,wrap(w-d))));
 double env=r>=3?0.:exp(-.5*r*r)*amp*probe[x%5]*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
 if(upper&&((x+y+w)&1))env=-env;
 double ca,sa;
 sincos(momentum0*.2*cent(wrap(w-d))/REF,&sa,&ca);
 double a=0,b=0;
 for(unsigned z=0;z<5;z++){a+=sq[k+z*V];b+=sp[k+z*V];}
 a*=.2;b*=.2;
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  double f=mode==0?0.:mode==1?sq[i]:mode==2?a:sq[i]-a;
  double g=mode==0?0.:mode==1?sp[i]:mode==2?b:sp[i]-b;
  double cr=ca*co[z]-sa*si[z],sr=sa*co[z]+ca*si[z];
  if(mode==4)f=g=6.612578568528557e-05;
  if(SPECTRAL){
   q[i]=f+amp*(waveq[k].x*co[z]-waveq[k].y*si[z]);
   p[i]=g+amp*(wavep[k].x*co[z]-wavep[k].y*si[z]);
   continue;
  }
  q[i]=f+env*cr;
  p[i]=g+env*(re*cr-im*sr);
 }
}
__device__ void harmonic(const double*u,int k,double&x,double&y){
 x=0.;y=0.;
 for(unsigned z=1;z<5;z++){
  double a=.2*(u[k+z*V]-u[k]);
  x+=a*co[z];y-=a*si[z];
 }
}
__device__ void accumulate(double*d,double*partial){
 __shared__ double tmp[NC][BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 for(int c=0;c<NC;c++){
  double val=warpSum(d[c]);
  if(lane==0)tmp[c][warp]=val;
 }
 __syncthreads();
 if(!warp){
  for(int c=0;c<NC;c++){
   double val=warpSum(lane<BS/32?tmp[c][lane]:0.);
   if(!lane)partial[c*NB+blockIdx.x]=val;
  }
 }
}
__global__ void momentum(const double*q,const double*p,const double*prod,const double*src,double gamma,double*partial){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  double mu=0.,pr=0.,pii=0.,fr=0.,fi=0.;
  double f0=src[k]-L<false>(src,x,y,w,0)/C;
  for(unsigned z=0;z<5;z++){
   double a=.2*p[k+z*V],b=.2*gamma*prod[k+z*V];
   double c=cos(2*M_PI*z/5),s=sin(2*M_PI*z/5);
   mu+=a;pr+=a*c;pii-=a*s;fr+=b*c;fi-=b*s;
  }
  double mr=0.;
  for(unsigned z=0;z<5;z++)mr+=.2*gamma*prod[k+z*V];
  for(int t=0;t<2;t++){
   int hop=t?4:2;
   int ia=k+M*n*(Wi(w+hop)-w),ib=k+M*n*(Wi(w-hop)-w);
   double u=0.,v=0.,dm=0.,dp=0.,df=0.;
   for(unsigned z=0;z<5;z++){
    double diff=.2*(q[ia+z*V]-q[ib+z*V])/(.4*hop);
    u+=diff*cos(2*M_PI*z/5);v-=diff*sin(2*M_PI*z/5);
    dm+=diff;dp+=diff*(p[k+z*V]-mu);df+=diff*(gamma*prod[k+z*V]-mr);
   }
   double p1=2*(pr*u+pii*v),f1=2*(fr*u+fi*v);
   double weight=(x>0&&x<H?2.:1.);
   d[6*t]=weight*mu*dm/.2;d[6*t+1]=weight*p1/.2;d[6*t+2]=weight*(dp-p1)/.2;
   d[6*t+3]=-.2*weight*f0*dm;d[6*t+4]=-.2*weight*f1;d[6*t+5]=-.2*weight*(df-f1);
  }
 }
 accumulate(d,partial);
}
__global__ void saveplus(const double*q,const double*p,const double*b,double*cache){
 unsigned k=blockIdx.x*BS+threadIdx.x;
 if(k<V){
  double ar,ai,pr,pii;
  harmonic(q,k,ar,ai);harmonic(p,k,pr,pii);
  cache[k]=ar;cache[k+V]=ai;cache[k+2u*V]=pr;cache[k+3u*V]=pii;cache[k+4u*V]=b[k];
 }
}
__device__ void odd(const double*q,const double*sq,const double*b,const double*cache,unsigned k,bool final,int mode,double&ar,double&ai,double&bi){
 double ur,ui;harmonic(q,k,ur,ui);
 if(final){
  ar=.5*(cache[k]-ur);ai=.5*(cache[k+V]-ui);bi=.5*(cache[k+4u*V]+b[k]);
 }else{
  ar=0.;ai=0.;bi=b[k];if(mode==1||mode==3)harmonic(sq,k,ar,ai);
  ar-=ur;ai-=ui;
 }
}
__global__ void readout(const double*q,const double*p,const double*sq,const double*sp,const double*b,const double*cache,double*partial,int center,int mode,double gamma,double momentum0,double speed,bool upper,bool final){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  int pos=cent(wrap(w-center));
  double X=.2*pos/REF;
  double ar,ai,pr,pii,bi;
  odd(q,sq,b,cache,k,final,mode,ar,ai,bi);
  harmonic(p,k,pr,pii);
  if(final){pr=.5*(cache[k+2u*V]-pr);pii=.5*(cache[k+3u*V]-pii);}
  else{
   double a=0,b0=0;if(mode==1||mode==3)harmonic(sp,k,a,b0);
   pr=a-pr;pii=b0-pii;
  }
  double rho=-(pr*ai-pii*ar)/.2;
  d[0]=rho;d[1]=rho*X;d[3]=fabs(rho);d[4]=rho*bi;
  for(int t=0;t<6;t++){
   int len=t<2?1:t<4?4:5,hop=t%2?-len:len;
   int jj=Wi(w+hop),j=k+M*n*(jj-w);
   double br,bb,bj;
   odd(q,sq,b,cache,j,final,mode,br,bb,bj);
   double neutral=len==1?K:len==4?0.:W5;
   double bond=len==1?.8*K:len==4?.2*K:0.;
   d[2]+=.5*(neutral-gamma*bond*(bi+bj))*(ar*bb-ai*br)*.2*(cent(wrap(jj-center))-pos);
   if(len==5)d[5]+=.5*rho*bj*(hop>0?REF:-REF);
  }
  double u=X-(final?8*speed:0.);
  double r2=square(.2*cent(x)/REF)+square(.2*cent(y)/REF)+square(u);
  if(r2<225.){
   double weight=exp(-r2/50.)*probe[x%5]*(upper&&((x+y+w)&1)?-1.:1.);
   double sn,cs;sincos(momentum0*u,&sn,&cs);
   d[6]=weight*(ar*cs+ai*sn);d[7]=weight*(ai*cs-ar*sn);
  }else d[8]=fabs(rho);
  d[9]=ar*ar+ai*ai;
  for(int hop=2;hop<=4;hop+=2){
   double r1,i1,r2,i2,tmp;
   odd(q,sq,b,cache,k+M*n*(wrap(w+hop)-w),final,mode,r1,i1,tmp);
   odd(q,sq,b,cache,k+M*n*(wrap(w-hop)-w),final,mode,r2,i2,tmp);
   d[9+hop/2]=(pr*(r1-r2)+pii*(i1-i2))/(.4*hop*.2);
  }
  for(int c=0;c<NC;c++)d[c]*=(x>0&&x<H?2:1)*(MIRROR&&(w==0||w==H)?.5:1.);
 }
 accumulate(d,partial);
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
constexpr int degree=128;
constexpr double mid=7.2534536523020972,span=7.093453652302097;
__device__ __constant__ double2 coeff[degree+1]={
{0.8408990287457675,0.48079090205361702},
{-0.16663215276877838,0.30258473608858755},
{-0.018991446340010366,-0.043249271108051636},
{-0.01454635417606176,0.034189155530274323},
{-0.011140831175228337,-0.00094643550534673996},
{-0.0085325556982072167,0.012756430309888305},
{-0.0065349243282146353,0.0019271577884554705},
{-0.0050049758724277742,0.0060648096394060134},
{-0.0038332170670751977,0.0016083863167363588},
{-0.0029357889942892442,0.0031282367601058263},
{-0.0022484656799174343,0.0010472620458404224},
{-0.0017220576559149525,0.0016724813314184285},
{-0.0013188916320951241,0.00063207852258509727},
{-0.0010101143427081632,0.00091095618708664748},
{-0.00077362761315275983,0.00036873141397725424},
{-0.0005925068663293877,0.00050155463226154149},
{-0.00045378988634701251,0.00021109676003683306},
{-0.00034754915538203282,0.00027803294982098385},
{-0.00026618137389340158,0.00011939974466333374},
{-0.00020386331749212071,0.00015483599508187105},
{-0.0001561350879328828,6.6942413650742047e-05},
{-0.00011958093287016435,8.6512219291927256e-05},
{-9.1584791705085004e-05,3.7264180604742256e-05},
{-7.0143072731577077e-05,4.8457580100281756e-05},
{-5.3721262675297843e-05,2.0611220632837317e-05},
{-4.1144106624050576e-05,2.7195793788233549e-05},
{-3.1511498903855339e-05,1.1329901874190402e-05},
{-2.4134065474786417e-05,1.5288149504647259e-05},
{-1.8483827700923777e-05,6.1882962432362533e-06},
{-1.4156416656565801e-05,8.6066088653095501e-06},
{-1.0842133772404435e-05,3.3565847789186871e-06},
{-8.3037867267372519e-06,4.8515602127091618e-06},
{-6.3597143750446315e-06,1.8063702889207578e-06},
{-4.8707858546801045e-06,2.7382873997646177e-06},
{-3.7304434515247158e-06,9.6318904503212152e-07},
{-2.8570766112902029e-06,1.5474716106278506e-06},
{-2.1881813434031303e-06,5.0789668641231688e-07},
{-1.6758870139065816e-06,8.756453800803559e-07},
{-1.2835304044168472e-06,2.6412074181998835e-07},
{-9.8303184205600904e-07,4.9616627852647108e-07},
{-7.5288563441719782e-07,1.3490910331485894e-07},
{-5.766209741190604e-07,2.815563279555536e-07},
{-4.4162318016284457e-07,6.7268966108784072e-08},
{-3.3823090269840584e-07,1.6002992553774075e-07},
{-2.5904469997558885e-07,3.2416529569435717e-08},
{-1.9839747267159952e-07,9.1118423330492227e-08},
{-1.5194889959635843e-07,1.4829219850451209e-08},
{-1.1637481020776295e-07,5.1983233334981355e-08},
{-8.9129282523629674e-08,6.2062308063575615e-09},
{-6.8262443881022763e-08,2.9721217829790849e-08},
{-5.2280924365549091e-08,2.1535211103269051e-09},
{-4.0040978776729035e-08,1.7034149959647357e-08},
{-3.0666634066875225e-08,3.7420005254784432e-10},
{-2.3486999139489201e-08,9.7889993499797256e-09},
{-1.7988252430339142e-08,-3.1323050274428078e-10},
{-1.3776864281679656e-08,5.6421025722627032e-09},
{-1.0551441813600436e-08,-5.0371895271002036e-10},
{-8.0811509330080549e-09,3.2625325205945662e-09},
{-6.1892018370448849e-09,-4.8813955755996571e-10},
{-4.7401935585849166e-09,1.8932549792033569e-09},
{-3.6304255770843873e-09,-4.026313959073737e-10},
{-2.7804734414405355e-09,1.1028923168629408e-09},
{-2.1295130797152899e-09,-3.0655325927696762e-10},
{-1.6309536599861139e-09,6.451369118520183e-10},
{-1.2491176405401462e-09,-2.2251634035515538e-10},
{-9.5667511083779373e-10,3.7903901569373593e-10},
{-7.3269996068102937e-10,-1.5649488538613276e-10},
{-5.6116144269211096e-10,2.2373520182066838e-10},
{-4.2978233239675994e-10,-1.0763439895480697e-10},
{-3.291622646125976e-10,1.3270755398195534e-10},
{-2.5209932206290021e-10,-7.2818809360817725e-11},
{-1.9307706170698072e-10,7.9111454253118067e-11},
{-1.4787485301472232e-10,-4.8648499433783052e-11},
{-1.1325479437398491e-10,4.7403531218942729e-11},
{-8.6740190815323259e-11,-3.218258934441009e-11},
{-6.6431834513903335e-11,2.8552353079565497e-11},
{-5.0879075217812215e-11,-2.112323217053324e-11},
{-3.8967466140446007e-11,1.7287077402428162e-11},
{-2.984344743238985e-11,-1.3776822971279731e-11},
{-2.2857673077165876e-11,1.0520117201029048e-11},
{-1.75055515059825e-11,-8.939448065527298e-12},
{-1.3407472450449316e-11,6.4341870602842679e-12},
{-1.0268259831145874e-11,-5.7762027261010771e-12},
{-7.8644613082701252e-12,3.9539133380968924e-12},
{-6.0233471585024317e-12,-3.7191999341243875e-12},
{-4.6133321060591159e-12,2.4407750986314475e-12},
{-3.533775800869084e-12,-2.3882174119503456e-12},
{-2.7051664622685387e-12,1.5140059785566113e-12},
{-2.0714723678234327e-12,-1.5290150855916352e-12},
{-1.5877264797635503e-12,9.4239021307293254e-13},
{-1.2153459391216898e-12,-9.7720883644671248e-13},
{-9.3053491886756212e-13,5.8926487855068353e-13},
{-7.1457573406065282e-13,-6.2414476273534069e-13},
{-5.4569379004105849e-13,3.7044402681279346e-13},
{-4.1605186025420009e-13,-3.9586086780457152e-13},
{-3.2220532597787392e-13,2.3269276283111647e-13},
{-2.4522666341141031e-13,-2.524531758228872e-13},
{-1.9007986001428213e-13,1.4721944654696355e-13},
{-1.4145397872510675e-13,-1.5869095351206484e-13},
{-1.0948816994097582e-13,9.4556949703034293e-14},
{-8.6100770339391647e-14,-1.0189350143523842e-13},
{-6.4768069379939064e-14,5.9894007596827904e-14},
{-4.9188136677365095e-14,-6.3631457467358673e-14},
{-3.8279594067030381e-14,3.8521787044671751e-14},
{-2.8982790830928834e-14,-4.0024878349793555e-14},
{-2.3079860573160978e-14,2.3924784408376615e-14},
{-1.7857690695101403e-14,-2.5756529579230771e-14},
{-1.349223365681735e-14,1.5599075647181916e-14},
{-9.449980674283015e-15,-1.5778542446947316e-14},
{-8.1358327735404912e-15,9.9953839184706381e-15},
{-6.6808775037782014e-15,-1.0346366843242034e-14},
{-3.6320281499154991e-15,6.6391810364001876e-15},
{-4.5369524109828419e-15,-7.0337446533407649e-15},
{-1.9524007790257952e-15,4.0482000008570072e-15},
{-1.7550082209976531e-15,-4.2570131041129791e-15},
{-1.546211211367679e-15,2.4271669811265668e-15},
{-3.0775688529723066e-15,-3.3237174744773536e-15},
{-1.0817220600159438e-15,1.4498637547163441e-15},
{-1.1574044538531156e-15,-2.1680244506941653e-15},
{-6.1824765413501931e-16,4.6952984442084553e-16},
{-1.0621115532211123e-15,-1.7583590833369911e-15},
{3.5044887049815246e-16,1.5366554091732296e-16},
{1.4007553255333816e-16,-1.2662875746073405e-15},
{3.8811523981642504e-15,2.714965059681055e-16},
{1.4288429380643342e-16,-1.4806923658646116e-15},
{-5.8448661492335741e-16,-1.1670131956067684e-15},
{-5.9044295060844965e-16,-1.40906048358121e-15},
{-1.0753930298340597e-17,-4.6077067671328881e-16},
{5.0610557411623347e-16,-4.3450757315072197e-16}
};
__device__ double2 cadd2(double2 a,double2 b){return make_double2(a.x+b.x,a.y+b.y);}
__device__ double2 mul(double s,double2 a){return make_double2(s*a.x,s*a.y);}
__device__ double2 cmul(double2 a,double2 b){return make_double2(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x);}
__global__ void envelope(double2*f,int center,double p){
 int k=blockIdx.x*BS+threadIdx.x;
 if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n,ww=wrap(w-center);
 double r=.04*sqrt(double(radius2(x,y,ww)));
 double amp=r>=3?0.:exp(-.5*r*r)*probe[x%5]*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
 double s,c;sincos(.2*cent(ww)*p,&s,&c);
 f[k]=make_double2(amp*c,amp*s);
}
__global__ void clenshaw(const double2*f,const double2*v,double2*old,int t,const double*B,double gamma,int mode){
 int i=blockIdx.x*BS+threadIdx.x;
 if(i>=V)return;
 int x=i%M,y=i/M%n,w=i/M/n;
 double2 a=make_double2(co[x%5],si[x%5]),b=make_double2(a.x,-a.y);
 double2 u=cadd2(v[alongX(x+1,y,w)],v[alongX(x-1,y,w)]);
 u=cadd2(u,cadd2(cmul(a,v[i+M*(wrap(y+1)-y)]),cmul(b,v[i+M*(wrap(y-1)-y)])));
 u=cadd2(u,cadd2(v[i+M*n*(wrap(w+1)-w)],v[i+M*n*(wrap(w-1)-w)]));
 double2 l=cadd2(v[alongX(x+5,y,w)],v[alongX(x-5,y,w)]);
 l=cadd2(l,cadd2(v[i+M*(wrap(y+5)-y)],v[i+M*(wrap(y-5)-y)]));
 l=cadd2(l,cadd2(v[i+M*n*(wrap(w+5)-w)],v[i+M*n*(wrap(w-5)-w)]));
 double2 s=cadd2(mul(K,u),mul(W5,l));

 if(mode){
  double phi=6.612578568528557e-05;
  bool local=SPECTRAL==2 && mode!=4;
  double bi=local?B[i]:phi/sqrt(1.+phi*phi);
  double2 d=make_double2(0.,0.);
  #pragma unroll
  for(int h=0;h<4;h++){
   int r=h==0?1:h==1?-1:h==2?4:-4;
   double wgt=(h<2?.8:.2)*K;
   int j=alongX(x+r,y,w),k=i+M*(wrap(y+r)-y),m=i+M*n*(wrap(w+r)-w);
   double2 phase=(h==0||h==3)?a:b;
   d=cadd2(d,mul(wgt*(bi+(local?B[j]:bi)),cadd2(v[i],mul(-1.,v[j]))));
   d=cadd2(d,mul(wgt*(bi+(local?B[k]:bi)),cadd2(v[i],mul(-1.,cmul(phase,v[k])))));
   d=cadd2(d,mul(wgt*(bi+(local?B[m]:bi)),cadd2(v[i],mul(-1.,v[m]))));
  }
  s=cadd2(s,mul(gamma,d));
 }
 old[i]=cadd2(cadd2(mul((t?-2.:-1.)/span,s),mul(-1.,old[i])),cmul(coeff[t],f[i]));
}
__global__ void speedmoments(const double2*f,const double2*prev,double*part,const double*B,int mode,double gamma){
 int i=blockIdx.x*BS+threadIdx.x;
 double values[NC]={};
 if(i<V){
  int x=i%M,w=i/M/n;
  double2 a=f[i],b=prev[i];
  double weight=(x>0&&x<H?2.:1.);
  values[0]=weight*(b.y*a.x-b.x*a.y)/.2;
  double phi=6.612578568528557e-05;
  double b0=mode==4?phi/sqrt(1+phi*phi):0.;
  bool local=mode==1||mode==2;
  double bi=local?B[i]:b0;
  for(int hop=1;hop<=5;hop++){
   if(hop==2||hop==3)continue;
   int j=i+M*n*(wrap(w+hop)-w);
   double bj=local?B[j]:b0;
   double2 u=f[j];
   double bare=hop==1?K:hop==4?0.:W5;
   double blend=hop==1?.8*K:hop==4?.2*K:0.;
   values[1]+=weight*.2*hop*(bare-gamma*blend*(bi+bj))*(a.x*u.y-a.y*u.x);
  }
 }
 accumulate(values,part);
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
 double *cache=alloc(5ULL*V);
 double *partial=alloc(NC*NB),*output=alloc((40*REF+3)*NC);
 vector<double> host((40*REF+3)*NC);
 init<<<NB,BS>>>(q,p,1,amp,12.*REF,ar,ai,true);
 double *delta=alloc(V),*part=alloc(NB),*sums=alloc(T);
 int center,mode,sign,upper,r;double momentum0,speed;
 auto advance=[&](int t){
  if(RULE==0){prep<2><<<NB,BS>>>(q,lap,S,prod,src);}
  else{
   edgeFirst<<<NB,BS>>>(q,lap,S,delta);
   edgeSecond<<<NB,BS>>>(gamma,q,S,delta,prod,src);
  }
  if(t<T){
   localSum<<<NB,BS>>>(src,part);
   totalSum<<<1,BS>>>(part,sums+t);
  }
  if(t>=T){
   int z=t-T;
   if(!MIRROR){
    momentum<<<NB,BS>>>(q,p,prod,src,gamma,partial);
    reduce<<<NC,BS>>>(partial,output+z*NC);
   }else cudaMemset(output+z*NC,0,NC*8);
   if(z==0||z==40*REF){
    if(sign>0&&z>0)saveplus<<<NB,BS>>>(q,p,S,cache);
    if(sign<0){
     readout<<<NB,BS>>>(q,p,sq,sp,S,cache,partial,center,mode,gamma,momentum0,speed,upper,z>0);
     reduce<<<NC,BS>>>(partial,output+(40*REF+1+(z>0))*NC);
    }
   }
   if(z==40*REF)return;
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
 double2*f=nullptr,*v=nullptr,*old=nullptr;
 if(SPECTRAL){f=(double2*)alloc(2ULL*V);v=(double2*)alloc(2ULL*V);old=(double2*)alloc(2ULL*V);}
 auto response=[&](double p){
  envelope<<<NB,BS>>>(f,center,p);
  OK(cudaMemset(v,0,V*sizeof(double2)));
  OK(cudaMemset(old,0,V*sizeof(double2)));
  for(int t=degree;t>=0;--t){
   clenshaw<<<NB,BS>>>(f,v,old,t,S,gamma,mode);swap(v,old);
  }
  speedmoments<<<NB,BS>>>(f,v,partial,S,mode,gamma);
  reduce<<<NC,BS>>>(partial,output);
  double y[2];OK(cudaMemcpy(y,output,sizeof(y),cudaMemcpyDeviceToHost));
  return y[1]/y[0];
 };
 double root=0.,free_root=0.,slope=0.;
 for(int i=0;i<cases;i++){
  double width,real0,imag0;
  if(scanf("%d%d%d%d%lf%lf%lf%d%lf%lf",&center,&mode,&sign,&upper,&width,&real0,&imag0,&r,&momentum0,&speed)!=10)return 1;
  if(sign!=(i%2?-1:1))return 2;
  for(int z=0;z<5;z++){cc[z]=cos(2*M_PI*z*r/5);ss[z]=sin(2*M_PI*z*r/5);}
  OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
  OK(cudaMemcpyToSymbol(probe,r==1?ac:bc,sizeof(bc)));
  if(SPECTRAL){
   if(sign>0){
    edgeFirst<<<NB,BS>>>(sq,lap,S,delta);
    root=mode==0?momentum0:free_root;
    double y=response(root);
    for(int it=0;it<12&&fabs(y-speed)>1.e-12;it++){
     double sec=slope;
     if(mode==0){
      double h=.00005;
      double p1=response(root-h),p2=response(root+h);
      sec=(p2-p1)/(2*h);
     }
     if(!isfinite(sec)||sec<.02)return 15;
     root+=(speed-y)/sec;
     y=response(root);
    }
    if(mode==0){
     free_root=root;
     double h=.00005;
     double p1=response(root-h),p2=response(root+h);
     slope=(p2-p1)/(2*h);
     y=response(root);
    }
    if(!isfinite(y)||fabs(y-speed)>1.e-10||slope<.02)return 12;
    fprintf(stderr,"prepV %d %d %.17g %.17g %.17g %.17g\n",mode,r,speed,root,y,slope);
   }
   momentum0=root;
  }
  OK(cudaMemset(output,0,host.size()*8));
  inject<<<NB,BS>>>(sq,sp,q,p,center,mode,sign*b,real0,imag0,width*REF,upper,momentum0,f,v);
  for(int k=0;k<=40*REF;k++)advance(T+k);
  OK(cudaMemcpyFromSymbol(&guard,bad,4));
  if(guard)return 7;
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"trial %d %d %d %d %g %d %.17g %.17g\n",center,mode,sign,upper,width,r,momentum0,speed);
 }
}
