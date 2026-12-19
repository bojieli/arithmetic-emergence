#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <array>
#include <vector>
using namespace std;
constexpr double B=.95, m[2]={.4156269377774534,.3594356706798569};
struct Osc {double x=0,y=0,v=0,w=0;};
struct Node {Osc q[2];double s=0,p=0,U[2]={},cross[2]={},mass=0;};
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=h/atoi(argv[2]),T=atof(argv[3]),W[2];int n=ceil((sqrt(B)*T+100)/h),steps=lround(T/dt);
 vector<Node> a(n+1);
 scanf("%lf%lf",W,W+1);
 vector<double> A[2];for(auto&u:A)u.resize(n+1);
 for(int i=1;i<=n;i++){
  double rho,f[2];auto&z=a[i];
  scanf("%lf%lf%lf%lf%lf",&rho,f,f+1,&z.s,&z.p);
  for(int j=0;j<2;j++){
   A[j][i]=f[j]*i*h;z.U[j]=m[j]*m[j]*rho*rho;
   z.cross[j]=m[j]*m[j]*rho*f[j];z.mass+=.5*m[j]*m[j]*f[j]*f[j];
  }
 }
 for(int i=1;i<n;i++)for(int j=0;j<2;j++){
  double v=A[j][i];if(v>1e-12)a[i].U[j]=W[j]*W[j]+B*(A[j][i-1]-2*v+A[j][i+1])/(h*h*v);
 }
 auto drift=[&](double d){
  for(int i=1;i<n;i++){
   auto&z=a[i];z.s+=d*z.p;
   for(auto&u:z.q){u.x+=d*u.v;u.y+=d*u.w;}
  }
 };
 auto rotate=[&](double d){
  for(int j=0;j<2;j++){
   double c=cos(W[j]*d),s=sin(W[j]*d);
   for(int i=1;i<n;i++){
    auto&u=a[i].q[j];
    double x=c*u.x-s*u.y,v=c*u.v-s*u.w;
    u.y=c*u.y+s*u.x;u.w=c*u.w+s*u.v;u.x=x;u.v=v;
   }
  }
 };
 auto kick=[&](double d){
  double g=B/(h*h);
  for(int i=1;i<n;i++){
   auto&z=a[i];auto&l=a[i-1];auto&r=a[i+1];
   double G=g*(l.s+r.s-2*z.s)-z.mass*z.s;
   for(int j=0;j<2;j++){
    auto&u=z.q[j];G-=z.cross[j]*u.x;
    u.v+=d*(g*(l.q[j].x+r.q[j].x-2*u.x)-z.U[j]*u.x-2*z.cross[j]*z.s);
    u.w+=d*(g*(l.q[j].y+r.q[j].y-2*u.y)-z.U[j]*u.y);
   }
   z.p+=d*G;
  }
 };
 auto rec=[&](double t){
  printf("%.8f %.12g",t,a[1].s/h);
  for(int j=0;j<2;j++){
   auto&u=a[1].q[j];
   double r=-u.y/(A[j][1]*W[j]),f=-(m[j]*u.y+u.v)/(A[j][1]*(m[j]+W[j])*W[j]);
   double num=0,den=0;for(int i=1;i<n&&i*h<400;i++){
    auto&v=a[i].q[j];num+=A[j][i]*(W[j]*v.x-v.w);den+=W[j]*A[j][i]*A[j][i];
   }
   printf(" %.13g %.13g %.13g %.13g",r,f,u.x/A[j][1],num/den);
  }
  puts("");
 };
 rec(0);double k=1/(2-cbrt(2.));
 for(int it=1;it<=steps;it++){
  for(double c:{k,1-2*k,k}){
   double d=c*dt;rotate(d/2);drift(d/2);kick(d);drift(d/2);rotate(d/2);
  }
  if(it%lround(.5/dt)==0)rec(it*dt);
 }
}
