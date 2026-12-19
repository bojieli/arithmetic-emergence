#include <cmath>
#include <vector>
#include <complex>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Vec=vector<double>;
const double B=.95,mu=.9045084971874737,m=sqrt(mu),k=.5915727113446468;
int main(int argc,char** argv){
 int N=atoi(argv[1]),ref=atoi(argv[2]); double r=atof(argv[3]),h=2*M_PI/N,om=2*sqrt(3*B)*sin(h/2),amp=.5*2*sin(h/2)/h;
 double D2=12*pow(sin(k/2),2),tr=r*r+(B+mu*amp*amp)*D2, w=sqrt(.5*(tr+sqrt(tr*tr-4*B*D2*r*r)));
 complex<double> ratio=sqrt(3.)*amp*m*r*(polar(1.,k)-1.)/(w*w-r*r);
 int n=ceil(ref/(.05*h));double dt=1/(h*n);
 Vec u(N),v(N),y(N),p(N),flux(N),b(N),X(N),sn(N),cs(N),sc(N),ss(N);
 for(int j=0;j<N;j++){
  double l=j-N/3, theta=h*l;
  sn[j]=sin(theta);cs[j]=cos(theta);sc[j]=m*sqrt(3.)*amp*cos(theta+h/2);ss[j]=m*sqrt(3.)*amp*sin(theta+h/2);
  auto f=polar(exp(-l*l/(2*N)),k*l);
  u[j]=f.real();v[j]=w*f.imag();y[j]=(ratio*f).real();p[j]=w*(ratio*f).imag();
 }
 double start=0,e0=0,peak=0;
 for(int i=0;i<=n;i++){
  double C=cos(om*i*dt),S=sin(om*i*dt),d=dt*((i==0||i==n)?.5:1.);
  for(int j=0;j<N;j++){
   b[j]=C*sc[j]+S*ss[j];X[j]=h*m*(1.5+.5*(C*sn[j]-S*cs[j]));
  }
  if(i==0||i==n){
   double e=0,x=0,tail=0;
   for(int j=0;j<N;j++){
    double g=u[(j+1)%N]-u[j],z=r*y[j]+b[j]*g;
    double E=v[j]*v[j]+p[j]*p[j]+3*B*g*g+z*z+X[j]*X[j]*u[j]*u[j];
    e+=E;x+=E*(j-N/3)*h/sqrt(3.);if(j<N/40||j>N-N/40)tail+=E;
   }
   if(!i){start=x/e;e0=e;}
   else printf("%d %.2f %d %.12g %.12g %.12g\n",N,r,ref,x/e-start,e/e0,tail/e);
  }
  for(int j=0;j<N;j++){
   double g=u[(j+1)%N]-u[j],z=r*y[j]+b[j]*g;
   flux[j]=3*B*g+b[j]*z;
   p[j]-=d*r*z;
  }
  for(int j=0;j<N;j++){
   v[j]+=d*(flux[j]-flux[j?j-1:N-1]-X[j]*X[j]*u[j]);
   if(i<n){u[j]+=dt*v[j];y[j]+=dt*p[j];}
  }
 }
}
