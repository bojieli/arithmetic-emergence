#include <vector>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include "graph.h"
using namespace std;
constexpr double B=.95;
int main(int argc,char **argv){
 double h=atof(argv[1]),T=atof(argv[2]),cut=atof(argv[3]),dt=h/4;
 bool lin=atoi(argv[4]); int n=ceil((sqrt(B)*T+cut)/h);
 vector<double> q((n+1)*25),v(q),acc(q);
 for(int i=1;i<=n;i++){
  double X,Y,shift,rate,w,z;
  if(scanf("%lf%lf%lf%lf%lf%lf",&X,&Y,&shift,&rate,&w,&z)!=6)return 2;
  for(int j=0;j<25;j++){
   q[25*i+j]=X*r0[j]+Y*r1[j]+shift;
   v[25*i+j]=w*X*i0[j]+z*Y*i1[j]+rate;
  }
 }
 auto eval=[&](){
  for(int i=1;i<n;i++){
   double D[25];
   for(int j=0;j<25;j++){
    double f=q[25*i+j];
    D[j]=lin?2*f:(1+f)*(1+f)-1;
   }
   for(int j=0;j<25;j++){
    int a=25*i+j;
    double lap=B*((i+1)*(q[a+25]-q[a])-(i-1)*(q[a]-q[a-25]))/(i*h*h);
    double force=-(lin?1:1+q[a])*(4*D[j]-D[nx[j]]-D[px[j]]-D[ny[j]]-D[py[j]])/16;
    acc[a]=lap+force;
   }
  }
 };
 auto drift=[&](double s){for(int a=25;a<25*n;a++)q[a]+=s*v[a];};
 auto kick=[&](double s){for(int a=25;a<25*n;a++)v[a]+=s*acc[a];};
 auto rec=[&](double t){
  double E=0,non=0,inner=0,core=0,rest=0,port[4]={};
  for(int i=1;i<n;i++){
   double r=i*h,w=(r==24?.5:r<24),K=0,U=0,J=0,bv=0,bg=0,du[25];
   for(int j=0;j<25;j++){
    int a=25*i+j;
    double g=(q[a+25]-q[a])/h;
    bv+=v[a]/25;bg+=g/25;K+=v[a]*v[a]/50;J+=B*g*g/50;
    du[j]=lin?2*q[a]:q[a]*(2+q[a]);
   }
   for(int j=0;j<25;j++){
    double x=du[j]-du[nx[j]],y=du[j]-du[ny[j]];
    U+=(x*x+y*y)/1600;
   }
   double L=r*r*(K+U),G=r*(r+h)*J,H=L-r*r*bv*bv/2,I=G-r*(r+h)*B*bg*bg/2;
   E+=L+G;non+=H+I;inner+=w*H+(r<24?I:0);core+=w*L+(r<24?G:0);
   for(int l=0;l<2;l++){
    double s=0,d=0,g=0;
    for(auto basis:{l?r1:r0,l?i1:i0}){
      double x=0,y=0,z=0;
      for(int j=0;j<25;j++){
       int a=25*i+j;
       x+=q[a]*basis[j]/25;y+=v[a]*basis[j]/25;z+=(q[a+25]-q[a])*basis[j]/(25*h);
      }
      s+=x*x;d+=y*y;g+=z*z;
    }
    double m=l?m1:m0;
    double V=r*r*(d+m*m*s),F=r*(r+h)*B*g;
    port[2*l]+=V+F;port[2*l+1]+=w*V+(r<24?F:0);
   }
  }
  printf("%.6f %.15g %.15g %.15g %.15g",t,E*h,non*h,inner*h,core*h);
  for(int i=1;i<=2;i++){
   for(auto basis:{r0,i0,r1,i1}){
    double x=0;for(int j=0;j<25;j++)x+=q[25*i+j]*basis[j]/25;
    printf(" %.15g",x);
   }
   double u=0;for(int j=0;j<25;j++)u+=q[25*i+j]/25;
   printf(" %.15g",u);
  }
  for(double v:port)printf(" %.15g",v*h);
  puts("");
 };
 eval();rec(0);
 double w=1/(2-cbrt(2.));
 for(int i=1;i<=lround(T/dt);i++){
  for(double f:{w,1-2*w,w}){
   kick(f*dt/2);drift(f*dt);eval();kick(f*dt/2);
  }
  if(i%lround(.25/dt)==0)rec(i*dt);
 }
}
