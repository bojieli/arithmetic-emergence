#include <cmath>
#include <cstdlib>
#include <cstdio>
#include <algorithm>
#include <array>
#include <vector>
using namespace std;
using V=array<double,5>;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=h/atoi(argv[2]),T=atof(argv[3]),B=.95,m[]={.4156269377774534,.6724985119639574};
 int n=ceil((sqrt(B)*T+86)/h),steps=lround(T/dt);
 vector<V> x(n+1),v(n+1);
 for(int i=1;i<=n;i++){
  double r=i*h,f,g,U,w,z,b,p;
  if(scanf("%lf%lf%lf%lf%lf%lf%lf",&f,&g,&U,&w,&z,&b,&p)!=7)return 2;
  x[i]={r*f,0,r*g,0,r*(U+b)};v[i]={0,r*w*f,0,r*z*g,r*p};
 }
 auto kick=[&](double d){
  for(int i=1;i<n;i++){
   double r=i*h,u=1+x[i][4]/r,s=0;
   for(int j=0;j<5;j++){
    double a=B*(x[i-1][j]-2*x[i][j]+x[i+1][j])/(h*h);
    if(j<4){double q=m[j/2]*m[j/2]*x[i][j];s+=q*x[i][j];a-=q*u*u;}
    else a-=.5*u*s/r;
    v[i][j]+=d*a;
   }
  }
 };
 auto drift=[&](double d){for(int i=1;i<n;i++)for(int j=0;j<5;j++)x[i][j]+=d*v[i][j];};
 puts("t,total,non,inner,core,ar,ai,br,bi,mean,dar,dai,dbr,dbi");
 auto rec=[&](double t){
  double E=0,N=0,L=0,C=0;
  for(int i=1;i<n;i++){
   double r=i*h,u=1+x[i][4]/r;
   for(int j=0;j<5;j++){
    double g=(x[i+1][j]*i-x[i][j]*(i+1))/sqrt(i*(i+1.))/h;
    double w=j==4?.5:.25,k=w*v[i][j]*v[i][j],d=w*B*g*g;
    if(j<4)k+=w*u*u*m[j/2]*m[j/2]*x[i][j]*x[i][j];
    double local=k*clamp((24-r)/h+.5,0.,1.)+(r<24?d:0);
    E+=k+d;C+=local;
    if(j<4){N+=k+d;L+=local;}
   }
  }
  printf("%.4f,%.15g,%.15g,%.15g,%.15g",t,h*E,h*N,h*L,h*C);
  for(int j=0;j<5;j++)printf(",%.15g",x[1][j]/h/(j==4?1:2));
  for(int j=0;j<4;j++)printf(",%.15g",v[1][j]/(2*h));
  puts("");
 };
 double k=1/(2-cbrt(2.)),l=1-2*k;
 for(int it=0;it<=steps;it++){
  if(it%lround(.5/dt)==0)rec(it*dt);
  if(it==steps)break;
  drift(.5*k*dt);kick(k*dt);drift(.5*(k+l)*dt);kick(l*dt);drift(.5*(k+l)*dt);kick(k*dt);drift(.5*k*dt);
 }
}
