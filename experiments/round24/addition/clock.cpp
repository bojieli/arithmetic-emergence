#include <cmath>
#include <vector>
#include <cstdlib>
#include <cstdio>
#include <complex>
using namespace std;
using C=complex<double>;
int main(int argc,char**argv){
 int n=atoi(argv[1]),sub=atoi(argv[2]),r=atoi(argv[3]),L=atoi(argv[4]),kind=atoi(argv[5]),turns=atoi(argv[6]);
 int window=atoi(argv[8]);double v=atof(argv[7]),rho=.5,h=1./n,dt=h/sub,a=.1,B=2*M_PI*r/12,J=sin(B*h*h)/(h*h),C0=pow(2*sin(B*h*h/2)/(h*h),2);
 double l=rho*h*J,R=hypot(1,l),theta=atan(l),F=1+C0-2*pow(rho*J,2)/(1+R),g=1/sqrt(1-v*v/R),w=sqrt(F+3*a);
 if(kind==3){
   if(n%2) return 2;
   theta=(n/2)*(2*M_PI*r/(12*n*n));
   R=1; F=1+.75*C0; g=1/sqrt(1-v*v); w=sqrt(F+3*a);
 }
 int N=n*L,o=N/2;
 C phase=polar(1.,kind==1?N*theta:0.),forw=kind==3?polar(1.,theta):kind==2?C(1,l):C(R,0.);
 double mass=kind==3?F+2*(1-cos(theta))*n*n:kind==2?1+C0:F;
 vector<C> x(N+2),old(N+2),next(N+2),ang(N+2);
 for(int i=1;i<=N;i++){
    int j=i-1-o;double z=j*h,amp=exp(-.5*a*g*g*z*z/R);
    if(window){
      double t=(abs(z)-.35*L)/(.149*L);
      if(t>=1)amp=0;
      else if(t>0)amp*=1-t*t*t*(10+t*(-15+6*t));
    }
    x[i]=polar(amp,-w*g*v*z/R-(kind>=2?j*theta:0.));
    old[i]=x[i]*C(a*g*g*v*z/R,g*w);
    ang[i]=polar(1.,(2*M_PI/N)*j);
 }
 auto edges=[&](){x[0]=x[N]*conj(phase);x[N+1]=x[1]*phase;};
 auto spatial=[&](int i){return (forw*x[i+1]+conj(forw)*x[i-1]-2.*real(forw)*x[i])*(1.*n*n);};
 auto acc=[&](int i){return spatial(i)-x[i]*(mass+2*a-a*log(max(norm(x[i]),1.e-150)));};
 edges();for(int i=1;i<=N;i++)old[i]=x[i]-dt*old[i]+.5*dt*dt*acc(i);
 double last=0,travel=0;
 int end=int(1.3*turns*L/abs(v)/dt);int extra=0;
 for(int t=0;t<=end;t++){
   edges();
   C circular{};double I=0,E=0,Q=0,core=0;
   for(int i=1;i<=N;i++){
      next[i]=2.*x[i]-old[i]+dt*dt*acc(i);C d=(next[i]-old[i])*(.5/dt);
      double s=norm(x[i]);I+=s;circular+=ang[i]*s;
      E+=.5*(norm(d)-real(conj(x[i])*spatial(i))+s*(mass+3*a-a*log(max(s,1.e-150))));
      Q+=imag(conj(x[i])*d);
   }
   double angle=arg(circular);
   if(t)travel+=remainder(angle-last,2*M_PI)*L/(2*M_PI);
   last=angle;
   for(int i=1;i<=N;i++)if(abs(remainder((i-1-o)*h-travel,L))<=5)core+=norm(x[i]);
   if(t%sub==0||abs(travel)>=turns*L-1){
     printf("%.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g\n",t*dt,travel,real(x[o+1]),imag(x[o+1]),abs(circular)/I,core/I,E*h,Q*h);
   }
   if(abs(travel)>=turns*L&&++extra==3*n*sub)break;
   old.swap(x);x.swap(next);
 }
}
