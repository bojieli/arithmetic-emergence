#include <cmath>
#include <vector>
#include <cstdlib>
#include <cstdio>
#include <complex>
using namespace std;
using C=complex<double>;
int main(int argc,char**argv){
 int n=atoi(argv[1]),sub=atoi(argv[2]),r=atoi(argv[3]),L=atoi(argv[4]),kind=2;
 int window=1;double v=atof(argv[5]),rho=.5,h=1./n,dt=h/sub,a=.1,B=2*M_PI*r/12,J=sin(B*h*h)/(h*h),C0=pow(2*sin(B*h*h/2)/(h*h),2);
 double l=rho*h*J,R=hypot(1,l),theta=atan(l),F=1+C0-2*pow(rho*J,2)/(1+R),g=1/sqrt(1-v*v/R),w=sqrt(F+3*a);
 int N=n*L,o=N/2;
 C phase=polar(1.,kind==1?N*theta:0.),forw=kind==2?C(1,l):C(R,0.);
 double mass=kind==2?1+C0:F;
 vector<C> x(N+2),old(N+2),next(N+2);
 for(int i=1;i<=N;i++){
    int j=i-1-o;double z=j*h,amp=exp(-.5*a*g*g*z*z/R);
    if(window){
      double t=(abs(z)-.35*L)/(.149*L);
      if(t>=1)amp=0;
      else if(t>0)amp*=1-t*t*t*(10+t*(-15+6*t));
    }
    x[i]=polar(amp,-w*g*v*z/R-(kind==2?j*theta:0.));
    old[i]=x[i]*C(a*g*g*v*z/R,g*w);

 }
 auto edges=[&](){x[0]=x[N]*conj(phase);x[N+1]=x[1]*phase;};
 auto spatial=[&](int i){return (forw*x[i+1]+conj(forw)*x[i-1]-2.*real(forw)*x[i])*(1.*n*n);};
 auto acc=[&](int i){return spatial(i)-x[i]*(mass+2*a-a*log(max(norm(x[i]),1.e-150)));};
 edges();for(int i=1;i<=N;i++)old[i]=x[i]-dt*old[i]+.5*dt*dt*acc(i);
 int steps=3*L*n*sub;
 for(int t=0;t<=steps;t++){
   if(t==0||t>=L*n*sub){
      for(int j:{0,n/4,-n/4}) {
         C u=x[o+1+j];
         printf("%.16g %.16g ",real(u),imag(u));
      }
      printf("\n");
   }
   edges();
   for(int i=1;i<=N;i++)next[i]=2.*x[i]-old[i]+dt*dt*acc(i);
   old.swap(x);x.swap(next);
 }
}
