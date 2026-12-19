#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include "native.h"
using namespace std;
const double B=.95;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=h/atoi(argv[2]),T=atof(argv[3]),W=atof(argv[4]),A=atof(argv[5]);int mean=atoi(argv[6]),full=atoi(argv[7]);
 int n=ceil((sqrt(B)*T+86)/h),N=(n+1)*25;
 vector<double> u(N),p(N),a(N);
 FILE *f=argc>8?fopen(argv[8],"r"):nullptr;
 for(int i=1;i<=n;i++){
  double r=i*h,F=A*exp(-.5*r*r/(W*W)),G=F,phi=-.5*(m0*m0+m1*m1)*A*A*sqrt(M_PI)*W*W*W*erf(r/W)/(4*B*r),w=m0,v=m1;
  if(f&&fscanf(f,"%lf%lf%lf%lf%lf",&F,&G,&phi,&w,&v)!=5)return 2;
  for(int j=0;j<25;j++){
   u[i*25+j]=r*(mean*phi+F*r0[j]+G*r1[j]);
   p[i*25+j]=r*(w*F*i0[j]+v*G*i1[j]);
  }
 }
 auto kick=[&](double d){
 for(int i=1;i<n;i++){
  double r=i*h,z[25];int l=i*25;
  for(int j=0;j<25;j++){double q=u[l+j];z[j]=full?q*(2+q/r):2*q;}
  for(int j=0;j<25;j++){
   int b=l+j;
   double lap=(u[b+25]+u[b-25]-2*u[b])*B/(h*h);
   p[b]+=d*(lap+(full?1+u[b]/r:1)*(z[nx[j]]+z[px[j]]+z[ny[j]]+z[py[j]]-4*z[j])/16);
  }
 }};
 auto drift=[&](double d){for(int b=25;b<n*25;b++)u[b]+=d*p[b];};
 puts("t,total,non,inner,core,ar,ai,br,bi,mean,far,fai,fbr,fbi,dar,dai,dbr,dbi,dfar,dfai,dfbr,dfbi");
 auto rec=[&](double t){
  for(int i=1;i<=48;i++){
    double vals[9]={};
    for(int j=0;j<25;j++){
     int b=i*25+j;
     vals[0]+=u[b];
     int a=1;
     for(auto w:{r0,i0,r1,i1}){
      vals[a++]+=u[b]*w[j];vals[a++]+=p[b]*w[j];
     }
    }
    for(double v:vals)printf(" %.9g",v/(25*i*h));
   }
   puts("");
 };
 double k=1/(2-cbrt(2.)),l=1-2*k;
 int stride=lround(.5/dt);
 for(int it=0;it<=lround(T/dt);it++){
  if(it%stride==0)rec(it*dt);
  if(it==lround(T/dt))break;
  drift(.5*k*dt);kick(k*dt);drift(.5*(k+l)*dt);kick(l*dt);drift(.5*(k+l)*dt);kick(k*dt);drift(.5*k*dt);
 }
}
