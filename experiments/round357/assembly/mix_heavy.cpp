#include <iostream>
#include <iomanip>
#include <complex>
#include <vector>
#include <cmath>
#include <cassert>
#include <cstdlib>
using namespace std;
using Z=complex<double>;
using V=vector<double>;
using U=vector<Z>;
constexpr double pi=3.14159265358979323846;
int main(int argc,char**argv){
 assert(argc==12);double rho=atof(argv[11]);
 int inward=atoi(argv[1]),B=atoi(argv[2]);
 double angle=atof(argv[3]),h=atof(argv[4]),dt=atof(argv[5]),R=atof(argv[6]),T=atof(argv[7]),focus=atof(argv[8]),rad=atof(argv[9]),chirp=atof(argv[10]);
 int n=lround(R/h),steps=lround(T/dt),stride=lround(20/dt);double ratio=dt/h;
 assert(ratio<=1&&abs(stride*dt-20)<1e-9&&abs(n*h-R)<1e-9&&abs(steps*dt-T)<1e-9);
 V v(n+1),old(n+1),next(n+1),ir(n+1);U a(n+1),b(n+1),inv(n+1),upper(n+1),p(n+1),q(n+1),rot(n+1,1.);
 Z off(0,-dt/(2*h*h)),diag=1.-2.*off;
 auto pulse=[](double r,double d,double w,double phase)->Z{
   if(abs(r-d)>=w*.5)return {};
   double c=cos(pi*(r-d)/w);return polar(sqrt(4/(3*w))*c*c,phase);};
 for(int j=1;j<=n;j++){
   double r=h*j;ir[j]=1/r;
   if(inward)a[j]=pulse(r,78,96,-inward*r*r/(4*focus));
   if(B)b[j]=pulse(r,rad,500,angle*pi-.25*r*r*chirp);
   inv[j]=1./(diag-off*upper[j-1]);upper[j]=off*inv[j];
   old[j]=.5*dt*dt*(norm(a[j])+norm(b[j])+2*rho*real(conj(a[j])*(b[j])))*ir[j];
 }

 auto set_shell=[&](bool broad,double alpha){
  double norm2=0;
  for(int j=1;j<=n;j++){
   double r=h*j;
   a[j]=pulse(r,broad?170:78,broad?220:96,-alpha*r*r/4);
   norm2+=h*norm(a[j]);
  }
  double w=sqrt(.5/norm2),ke=0;
  for(int j=1;j<=n;j++){a[j]*=w;ke+=norm(a[j]-a[j-1])/h;}
  return ke;
 };
 if(inward){
  double want=set_shell(false,1./3200);
  if(inward<0){
   double low=0,high=.002;
   for(int k=0;k<55;k++){
    double split=.5*(low+high);
    if(set_shell(true,-split)<want)low=split;else high=split;
   }
   assert(abs(set_shell(true,-high)-want)<1e-14);
   cerr<<setprecision(16)<<h<<" "<<high<<" "<<want<<endl;
  }
 }
 for(int j=1;j<=n;j++){a[j]*=sqrt(1.4);b[j]*=sqrt(.6);}
 for(int j=1;j<=n;j++)old[j]=.5*dt*dt*(norm(a[j])+norm(b[j])+2*rho*real(conj(a[j])*(b[j])))*ir[j];
 cout<<setprecision(15);
 double flux=0,prev=0;
 for(int m=0;m<=steps;m++){
   for(int j=1;j<n;j++){
    double z=v[j]*ir[j];
    next[j]=2*v[j]-old[j]+ratio*ratio*(v[j-1]+v[j+1]-2*v[j])+dt*dt*((norm(a[j])+norm(b[j])+2*rho*real(conj(a[j])*(b[j])))*ir[j]-v[j]*z*z*z*z);
   }
   next[n]=v[n-1]+(ratio-1)/(ratio+1)*(next[n-1]-v[n]);
   double z=v[n]/R;
   double vr=(v[n]-v[n-1]+.5*((next[n]-2*v[n]+old[n])/(ratio*ratio)+h*h*v[n]*z*z*z*z))/h;
   double ff=-vr*(next[n]-old[n])/(2*dt);
   if(m)flux+=.5*dt*(prev+ff);
   prev=ff;
   if(m%stride==0){
    double sums[4][4]={},energy=0,edge=0;
    Z pa=0.,pb=0.;
    for(int j=1;j<=n;j++){
     double r=h*j,vel=(next[j]-old[j])/(2*dt),s=j==n?.5:1.,z=v[j]*ir[j];
     Z ab=conj(a[j])*b[j];
     double l[]={norm(a[j]),norm(b[j]),ab.real(),ab.imag()};
     for(int i=0;i<4;i++){
      double radius=(i==0?2*R:i==1?50.:i==2?100.:200.);
      if(r>radius)continue;
      for(int k=0;k<4;k++)sums[i][k]+=(r==radius?.5:1.)*h*l[k];
     }
     if(r>.9*R)edge+=(norm(a[j])+norm(b[j])+2*rho*real(conj(a[j])*(b[j])))*h;
     energy+=(norm(a[j]-pa)+norm(b[j]-pb)+2*rho*real(conj(a[j]-pa)*(b[j]-pb)))/h+.5*pow(v[j]-v[j-1],2)/h+h*s*(.5*vel*vel+r*r*pow(z,6)/6-z*(norm(a[j])+norm(b[j])+2*rho*real(conj(a[j])*(b[j]))));
     pa=a[j];pb=b[j];
    }
    cout<<m*dt<<" "<<energy<<" "<<flux<<" "<<edge;
    for(auto &row:sums)for(double x:row)cout<<" "<<x;
    cout<<'\n';
   }
   if(m==steps)break;
   for(int j=1;j<n;j++){
    a[j]*=rot[j];b[j]*=rot[j];
    p[j]=(a[j]-off*p[j-1])*inv[j];
    q[j]=(b[j]-off*q[j-1])*inv[j];
   }
   for(int j=n-1;j>=1;j--){
    p[j]-=upper[j]*p[j+1];q[j]-=upper[j]*q[j+1];
    double x=.5*dt*next[j]*ir[j];rot[j]=Z(cos(x),sin(x));
    a[j]=(2.*p[j]-a[j])*rot[j];b[j]=(2.*q[j]-b[j])*rot[j];
   }
   v.swap(old);v.swap(next);
 }
}
