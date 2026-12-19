#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include "../../round1242/binding/graph.h"
using namespace std;
const double B=.95;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=h/atoi(argv[2]),T=atof(argv[3]),W=atof(argv[4]),A=atof(argv[5]);int mean=atoi(argv[6]),full=atoi(argv[7]);
 int n=ceil((sqrt(B)*T+86*W/16)/h),N=(n+1)*25;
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
 puts("t,total,non,inner,core,ar,ai,br,bi,mean,charge,charge24,scaled");
 double cs[3][5],sn[3][5];
 for(int k=1;k<=2;k++)for(int z=0;z<5;z++){
  cs[k][z]=cos(2*M_PI*k*z/5)/5;
  sn[k][z]=-sin(2*M_PI*k*z/5)/5;
 }
 auto rec=[&](double t){
 double global=0,inside=0,scaled=0; double E=0,Q=0,L=0,C=0,x=0,y=0,s=0,z=0,mu=0;
 for(int i=1;i<n;i++){
  double r=i*h,q[25],P=0,D=0,K=0,U=0,J=0;
  for(int j=0;j<25;j++){
   int b=i*25+j;
   q[j]=full?u[b]*(2+u[b]/r):2*u[b];
   double slope=(u[b+25]*i-u[b]*(i+1))/sqrt(i*(i+1.))/h;
   P+=p[b];D+=slope;K+=.5*p[b]*p[b];J+=.5*slope*slope*B;
   if(i==1){x+=u[b]*r0[j];y+=u[b]*i0[j];s+=u[b]*r1[j];z+=u[b]*i1[j];mu+=u[b];}
  }
  for(int j=0;j<25;j++){double l=q[nx[j]]-q[j],b=q[ny[j]]-q[j];U+=(l*l+b*b)/64;}
  double H=K+U-P*P/50,I=J-B*D*D/50;
  E+=K+J+U;Q+=H+I;
  double weight=clamp((24-r)/h+.5,0.,1.);
  for(int X=0;X<5;X++)for(int k=1;k<=2;k++){
   double ur=0,ui=0,pr=0,pi=0;
   for(int Z=0;Z<5;Z++){
    int j=i*25+5*X+Z;
    ur+=cs[k][Z]*u[j];ui+=sn[k][Z]*u[j];
    pr+=cs[k][Z]*p[j];pi+=sn[k][Z]*p[j];
   }
   double val=k*(ui*pr-ur*pi);
   global+=val;inside+=weight*val;
  }
  scaled+=H*clamp((1.5*W-r)/h+.5,0.,1.)+(r<1.5*W?I:0);
  L+=H*weight+(r<24?I:0); C+=(K+U)*weight+(r<24?J:0);
 }
 printf("%.2f,%.13g,%.13g,%.13g,%.13g,%.12g,%.12g,%.12g,%.12g,%.12g,%.17g,%.17g,%.17g\n",t,E*h/25,Q*h/25,L*h/25,C*h/25,x/25/h,y/25/h,s/25/h,z/25/h,mu/25/h,global*h/5,inside*h/5,scaled*h/25);
 };
 double k=1/(2-cbrt(2.)),l=1-2*k;
 int stride=lround(.5/dt);
 for(int it=0;it<=lround(T/dt);it++){
  if(it%stride==0)rec(it*dt);
  if(it==lround(T/dt))break;
  drift(.5*k*dt);kick(k*dt);drift(.5*(k+l)*dt);kick(l*dt);drift(.5*(k+l)*dt);kick(k*dt);drift(.5*k*dt);
 }
}
