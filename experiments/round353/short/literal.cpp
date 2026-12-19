#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
using namespace std;
constexpr int W=125,N=25*W;
constexpr double K0=.20890894205034952;
static int nb[N][10],rot[5][5][2];
// Unfolded ±1, ±4, ±5 stencil on the exact five-site transverse periods.
template<class T> struct Run {
 T q[2][N][5],a[N],s[N],F[N],K,H,C;
 T filter(const T*u,int i){
  auto l=nb[i];T v=0;
  for(int h=0;h<6;h++)v+=K*u[l[h]];
  return T(.5)*u[i]+(v+H*(4*u[i]+u[l[8]]+u[l[9]]))/C;
 }
 void go(int d,int mode,int tag,const int*f){
  K=K0/(d*d);H=1+K0-K;C=12*(1+K0);
  const double amps[]={1.,1.,.001,-.001,.01,-.01,.1,-.1,.1,-.1};
  T A=amps[mode];
  bool nl=mode>=2;
  for(int i=0;i<N;i++){
   int w=i/25;if(w>W/2)w-=W;
   double x=.2*w/d,z=x/20;
   double profile=mode==1?(w?sin(w*w*7.321+w*2.114):1.):exp(1-1/(1-z*z))*cos(8*x);
   if(mode>=8)profile=w?(w%2?-1:1)*cos(.173*w*w+.47*w):1.;
   for(int j=0;j<5;j++)q[0][i][j]=q[1][i][j]=(j==0&&i%25==0)?T(A*profile):0;
  }
  for(int t=0;t<4;t++){
   T gain=1.968+.008*log((t==1||t==2)?35.209983648649875:84.79318771573914);
   auto u=q[t%2],p=q[1-t%2];
   if(nl){
    for(int i=0;i<N;i++){T v=0;for(int j=0;j<5;j++)v+=u[i][j];a[i]=v/T(5);}
    for(int i=0;i<N;i++)s[i]=filter(a,i);
   }
   for(int i=0;i<N;i++){
    T L[5]={},G[5]={},U=0,E=0,inv=0,b=0;
    if(nl){inv=1/sqrt(1+s[i]*s[i]);b=s[i]*inv;}
    for(int axis=0;axis<3;axis++)for(int step:{1,-1,4,-4,5,-5}){
     int stride=axis==0?1:axis==1?5:25,width=axis==2?W:5;
     int u0=i/stride%width;
     int l=i+((u0+width+step)%width-u0)*stride;
     T m=abs(step)==1?K:abs(step)==5?H:0;
     T v=abs(step)==1?T(.8)*K:abs(step)==4?T(.2)*K:0;
     T da=0,mu=0;
     if(nl){
      T ds=s[i]-s[l];da=a[i]-a[l];
      mu=b+s[l]/sqrt(1+s[l]*s[l]);
      U+=m*mu*ds;E+=T(.5)*m*ds*ds;
     }
     for(int j=0;j<5;j++){
      int k=(j+(axis==1?step*f[i%5]:0)+25)%5;
      T dq=u[i][j]-u[l][k];
      L[j]+=m*dq;
      if(nl){T dc=dq-da;G[j]+=v*mu*dc;E+=T(.1)*v*dc*dc;}
     }
    }
    if(nl)F[i]=T(.032)*(U+inv*inv*inv*E)-s[i]*s[i]*s[i]*s[i]*s[i]/T(d*d*d*d);
    for(int j=0;j<5;j++)p[i][j]=gain*u[i][j]-p[i][j]+T(.04)*(-L[j]+T(.032)*G[j]);
   }
   if(nl)for(int i=0;i<N;i++){
    T delta=T(.04)*filter(F,i);for(int j=0;j<5;j++)p[i][j]+=delta;
   }
   if(t==1||t==3)for(int i:{6,9})for(int j=0;j<5;j++){
    double z=double(p[i][j])/A;
    if(!isfinite(z)||fwrite(&z,8,1,stdout)!=1)exit(2);
   }
  }
 }
};
template<class T> void study(){
 static Run<T> r;
 for(int d:{1,8,32}){
  for(int tag=0;tag<625;tag++){
   int f[5]={};int a=tag;
   for(int j=4;j>=1;j--){f[j]=a%5;a/=5;}
   for(int m:{6,7,8,9})r.go(d,m,tag,f);
  }
  fprintf(stderr,"done %zu %d\n",sizeof(T),d);fflush(stdout);
 }
}
int main(){
 for(int i=0;i<N;i++){
  int x=i%5,y=i/5%5,w=i/25;
  for(int j=0;j<10;j++){
   int h=(j<6?1:j<8?4:5)*(j%2?-1:1);
   int a=x,b=y,c=w;
   if(j<2)a=(a+5+h)%5;
   else if(j<4)b=(b+5+h)%5;
   else c=(c+W+h)%W;
   nb[i][j]=a+5*b+25*c;
  }
 }
 for(int k=0;k<5;k++)for(int j=0;j<5;j++)for(int h=0;h<2;h++)rot[k][j][h]=(j+5+(h?-1:1)*k)%5;
 study<double>();
}
