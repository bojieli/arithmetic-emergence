#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include "graph.h"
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
   u[i*25+j]=r*((mean!=0)*phi+F*r0[j]+G*r1[j]);
   p[i*25+j]=r*(w*F*i0[j]+v*G*i1[j]);
  }
 }
 vector<double> bg(n+1),vel(n+1);
 for(int i=1;i<=n;i++)for(int j=0;j<25;j++)bg[i]+=u[25*i+j]/25;
 auto kick=[&](double d){
 if(mean==2)for(int i=1;i<n;i++)vel[i]+=d*B*(bg[i+1]+bg[i-1]-2*bg[i])/(h*h);
 for(int i=1;i<n;i++){
  double r=i*h,z[25];int l=i*25;
  for(int j=0;j<25;j++){double q=u[l+j];z[j]=full?q*(2+q/r):2*q;}
  double S=0;
  for(int j=0;j<25;j++){
   int b=l+j;
   double l=z[nx[j]]-z[j],m=z[ny[j]]-z[j];
   S+=(l*l+m*m)/(32*25);
   double lap=(u[b+25]+u[b-25]-2*u[b])*B/(h*h);
   p[b]+=d*(lap+(full?1+u[b]/r:pow(1+bg[i]/r,2))*(z[nx[j]]+z[px[j]]+z[ny[j]]+z[py[j]]-4*z[j])/16);
  }
  if(mean==2)vel[i]-=d*(1+bg[i]/r)*S/r;
 }};
 auto drift=[&](double d){if(mean==2)for(int i=1;i<n;i++)bg[i]+=d*vel[i];for(int b=25;b<n*25;b++)u[b]+=d*p[b];};
 puts("t,total,non,inner,core,ar,ai,br,bi,mean");
 auto rec=[&](double t){
 double E=0,Q=0,L=0,C=0,x=0,y=0,s=0,z=0,mu=0;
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
  U*=pow(1+bg[i]/r,2);
  double H=K+U-P*P/50,I=J-B*D*D/50;
  double ds=(bg[i+1]*i-bg[i]*(i+1))/sqrt(i*(i+1.))/h;
  E+=H+I+12.5*(vel[i]*vel[i]+B*ds*ds);Q+=H+I;
  double weight=clamp((24-r)/h+.5,0.,1.);
  L+=H*weight+(r<24?I:0); C+=(K+U)*weight+(r<24?J:0);
 }
 printf("%.2f,%.13g,%.13g,%.13g,%.13g,%.12g,%.12g,%.12g,%.12g,%.12g\n",t,E*h/25,Q*h/25,L*h/25,C*h/25,x/25/h,y/25/h,s/25/h,z/25/h,bg[1]/h);
 };
 double k=1/(2-cbrt(2.)),l=1-2*k;
 int stride=lround(.5/dt);
 for(int it=0;it<=lround(T/dt);it++){
  if(it%stride==0)rec(it*dt);
  if(it==lround(T/dt))break;
  drift(.5*k*dt);kick(k*dt);drift(.5*(k+l)*dt);kick(l*dt);drift(.5*(k+l)*dt);kick(k*dt);drift(.5*k*dt);
 }
}
