#include <cmath>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <array>
using namespace std;
constexpr double K=.20890894205034952,C=12*(1+K),h=.2,A=84.79318771573914,B=35.209983648649875;
double fp(double x){return .2*log(abs(x))-.8;}
double f(double x){return (fp(x)-.2)*x;}
double beta(double lam){
 double u=1,v=1,r=h/2,s=-h/2;
 for(double t:{A,B,-B,-A}){
  double g=2+h*h*(fp(t)-lam);
  double a=g*u-v,b=g*r-s;v=u;u=a;s=r;r=b;
 }
 return sqrt(-2*(u-v)/(h*(r+s)));
}
struct Step{double diag,mix,mu;};
struct Track{
 double max_short=1,max_long=1,finish=0;
};
Track follow(double lam, double g, const vector<Step>&seq){
 bool uniform=lam==0;
 double b=uniform?1:beta(lam),d=beta(C-lam);
 using state=array<double,4>;
 state u{1,h*b/2,0,0},v{1,-h*b/2,0,0},w{0,0,1,h*d/2},x{0,0,1,-h*d/2};
 Track r;
 int n=0;
 for(Step z:seq){
  double l=h*h*(2*g*z.mu-1);
  double a=z.diag+lam*l,c=z.diag+(C-lam)*l;
  for(int i=0;i<(uniform?1:4);i++){
   double left=a*u[i]+z.mix*w[i]-v[i],right=c*w[i]+z.mix*u[i]-x[i];
   v[i]=u[i];u[i]=left;x[i]=w[i];w[i]=right;
  }
  if((++n)%4==0){
   double rms=0;
   if(uniform){rms=abs((u[0]+v[0])/2);}
   else{
    for(int i=0;i<4;i++){
     double y=(u[i]+v[i])/2,p=(u[i]-v[i])/(h*b),t=(w[i]+x[i])/2,q=(w[i]-x[i])/(h*d);
     rms+=y*y+p*p+t*t+q*q;
    }
    rms=sqrt(rms/4);
   }
   if(!isfinite(rms))abort();
   if(n<=4096)r.max_short=max(r.max_short,rms);
   r.max_long=max(r.max_long,rms);r.finish=rms;
  }
 }
 return r;
}
int main(){
 int k,ng;
 scanf("%d",&ng);
 vector<double> angular(ng),neutral={0};
 for(double&l:angular)scanf("%lf",&l);
 for(int n:{1200,1600,1700,1750,1800,1850,1900,2000,2400}){
  double t=acos(-1.)/n;
  neutral.push_back(4*K*pow(sin(t),2)+4*pow(sin(5*t),2));
 }
 double ca,cb,m,r;
 while(scanf("%d%lf%lf%lf%lf",&k,&ca,&cb,&m,&r)==5){
  double u=ca,v=ca,y=m,x=m,mp=0,ap=0;
  vector<Step> seq;
  int crossing=-1;
  for(int i=0;i<32768;i++){
   if(k==2){
    double carrier[]={ca,cb,-cb,-ca,-ca,-cb,cb,ca};
    u=carrier[i%8];y=(i%4==0||i%4==3)?m:r;
   }
   double a=fp(y+u),b=fp(y-u);
   seq.push_back({2+h*h*(a+b)/2,h*h*(a-b)/2,y});
   mp=max(mp,abs(y));ap=max(ap,abs(abs(u)-(i%4==0||i%4==3?A:B)));
   if(m*y<0&&crossing<0)crossing=i;
   if(k!=2){
    double fa=f(y+u),fb=f(y-u);
    double next=2*u-v+h*h*((fa-fb)/2-C*u),mean=2*y-x+h*h*((fa+fb)/2);
    v=u;u=next;x=y;y=mean;
   }
  }
  printf("%.17g %.17g %d %.17g\n",mp,ap,crossing,y);
  for(double l:neutral){
   auto z=follow(l,0,seq);
   printf("%.17g %.17g %.17g %.17g\n",l,z.max_short,z.max_long,z.finish);
  }
  for(double g:{0.,.001}){
   for(double l:angular){
    auto z=follow(l,g,seq);
    printf("%.17g %.17g %.17g %.17g\n",l,z.max_short,z.max_long,z.finish);
   }
  }
 }
}
