#include <cmath>
#include <complex>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
using C=complex<double>;
constexpr double tau=6.28318530717958647693;
int main(int argc,char**argv){
 double m=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]),T=atof(argv[4]),width=atof(argv[5]),L=atof(argv[6]),a=atof(argv[7]);
 int N=lround(L/h),n=lround(T/dt),stride=lround(1/dt);
 vector<C> f(N+4),p(N+4);const double mass=m*m;
 for(int j=2;j<=N+1;j++){
  double x=(j-2)*h-L/2;
  f[j]=exp(-.5*pow(x/width,2));
  p[j]=C(0,-(m+(1-pow(x/width,2))/(2*m*width*width)))*f[j];
 }
 double q0=0.,phi=0.,e0=0.,dmax=0.;C last=0.;
 printf("t x phase amp charge width energy retention jump\n");
 for(int i=0;i<=n;i++){
  double t=i*dt,b=t*tau/T,r=a*pow(sin(b),3),s=-2*mass*sqrt(1+r*r)*a*(3*tau/T)*pow(sin(b),2)*cos(b);
  f[0]=f[N];f[1]=f[N+1];f[N+2]=f[2];f[N+3]=f[3];
  double Q=0.,X=0.;
  for(int j=2;j<=N+1;j++){
   double q=-imag(conj(f[j])*p[j]);
   Q+=q;X+=q*((j-2)*h-L*.5);
  }
  X/=Q;
  if(!i)q0=Q;
  double E=0.,e=0.,w=0.;
  bool save=i%stride==0;
  for(int j=2;j<=N+1;j++){
   double d=(j-2)*h-L*.5-X,V=clamp(s*d+(argc>8?s*s*d*d/(4*mass*(1+r*r)):0.),-.75*mass,.75*mass);
   C lap=((-30.*f[j]+16.*(f[j+1]+f[j-1]))-(f[j+2]+f[j-2]))/(12*h*h);
   C acc=lap-(mass+V)*f[j];
   if(save){
    C vel=p[j]+(i?.5*dt:0)*acc;
    double en=.5*(norm(vel)+mass*norm(f[j])-real(conj(f[j])*lap));
    E+=en;if(abs(d)<2*width)e+=en;
    w-=imag(conj(f[j])*p[j])*d*d;
   }
   p[j]+=(i?dt:.5*dt)*acc;
  }
  if(save){
    int z=int(floor((X+L*.5)/h))+2;
    double u=(X+L*.5)/h+2-z;
    C center=-f[z-1]*(u*(u-1)*(u-2)/6)+f[z]*((u+1)*(u-1)*(u-2)/2)-f[z+1]*((u+1)*u*(u-2)/2)+f[z+2]*((u+1)*u*(u-1)/6);
    if(!i)e0=E;
    if(i){double inc=arg(last*conj(center));phi+=inc;dmax=max(dmax,abs(inc));}
    last=center;
    printf("%g %.12g %.13g %.12g %.13g %.12g %.12g %.12g %.12g\n",t,X,phi,abs(center),Q/q0,sqrt(max(w/Q,0.)),E/e0,e/e0,dmax);
  }
  for(int j=2;j<=N+1;j++)f[j]+=dt*p[j];
 }
}
