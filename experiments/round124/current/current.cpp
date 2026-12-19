#include <complex>
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <array>
using namespace std;
using Z=complex<double>;
using A=array<Z,5>;using R=array<double,5>;
const double k=.20890894205034952,C=12*(1+k),tau=2*acos(-1.);
R T(R v){R u;for(int i=0;i<5;i++)u[i]=v[i]-k*(2*v[i]-v[(i+1)%5]-v[(i+4)%5])/C;return u;}
int main(){
 double amp,ph,g;
 while(scanf("%lf%lf%lf",&amp,&ph,&g)==3){
 A a,p;R m{},l{},b{},pot;
 for(int i=0;i<5;i++){
  a[i]=amp*(i==0?1.:i==1||i==4?.483224:.134810);p[i]=a[i]*polar(1.,ph);
  pot[i]=2-2*cos(tau*i/5);
 }
 double j0=0,err=0,peak=0,mean=0;
 for(int t=0;t<=1000000;t++){
  mean=peak=0;double j=0;
  for(int i=0;i<5;i++){
   j+=imag(conj(p[i])*a[i])/5;mean+=m[i]/5;
   for(int z=0;z<5;z++)peak=max(peak,abs(m[i]+2*real(a[i]*polar(1.,tau*z/5))));
  }
  if(t==0)j0=j;
  err=max(err,abs(j0-j));
  if(t==128||peak>1||t==1000000)printf("%d %.16g %.16g %.16g %.16g\n",t,j0,err,mean,peak);
  if(peak>1)break;
  R s=T(m),r{};
  for(int i=0;i<5;i++)b[i]=s[i]/hypot(1.,s[i]);
  double f=.2*log(t%4==0||t%4==3?84.79318771573914:35.209983648649875)-.8;
  for(int i=0;i<5;i++){
   Z la=(1-2*g*b[i])*pot[i]*a[i];double M=2*pot[i]*norm(a[i]),h=0,L=0;
   for(int u:{(i+4)%5,(i+1)%5}){
    la+=(1-g*(b[i]+b[u]))*(a[i]-a[u]);
    double w=s[i]-s[u];M+=.5*w*w+norm(a[i]-a[u]);h+=(b[i]+b[u])*w;L+=m[i]-m[u];
   }
   r[i]=k*(M/pow(hypot(1.,s[i]),3)+h);
   p[i]=2.*a[i]-p[i]+.04*(f*a[i]-k*la);
   l[i]=2*m[i]-l[i]+.04*(f*m[i]-k*L);
  }
  R u=T(r);for(int i=0;i<5;i++)l[i]+=.04*g*u[i];
  a.swap(p);m.swap(l);
 }
 }
}
