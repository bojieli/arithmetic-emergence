#include <array>
#include <cmath>
#include <cstdio>
#include <complex>
using namespace std;
using Q=array<double,25>;
const double B=2*M_PI/5;
Q add(Q x,Q y,double dt){for(int i=0;i<25;i++)x[i]+=dt*y[i];return x;}
Q acc(Q u){
 Q out;
 for(int j=0;j<5;j++)for(int r=0;r<5;r++){
  int i=j*5+r;
  out[i]=(-1.3+.1*log(max(1e-100,u[i]*u[i])))*u[i]+.25*(u[(i+5)%25]+u[(i+20)%25]+u[j*5+(r+j)%5]+u[j*5+(r+5-j)%5]-4*u[i]);
 }
 return out;
}
int main(){
 int n,zero;double A,rho;
 double q[5]={1,1,1,1,1},lambda;
 for(int j=0;j<200;j++){
  double y[5];
  for(int i=0;i<5;i++)y[i]=(4+2*cos(B*i))*q[i]+q[(i+1)%5]+q[(i+4)%5];
  lambda=8-y[0];for(int i=0;i<5;i++)q[i]=y[i]/y[0];
 }
 while(scanf("%d%d%lf%lf",&n,&zero,&A,&rho)==4){
  Q x,v;
  for(int i=0;i<25;i++){
   x[i]=(zero?0:A)+.002*q[i/5]*cos(B*(i%5));
   v[i]=(zero?-sqrt(1.4*rho):0)-.002*q[i/5]*sqrt(1.3+.25*lambda)*sin(B*(i%5));
  }
  double prev=0;
  for(int j=0;j<=600;j++){
   double t;scanf("%lf",&t);
   int count=max(1,int(ceil((t-prev)*n)));
   double h=(t-prev)/count;prev=t;
   for(int m=0;m<count;m++){
    Q k1=acc(x),v2=add(v,k1,h/2),k2=acc(add(x,v,h/2)),v3=add(v,k2,h/2),k3=acc(add(x,v2,h/2)),v4=add(v,k3,h),k4=acc(add(x,v3,h));
    for(int i=0;i<25;i++){
     x[i]+=h*(v[i]+2*v2[i]+2*v3[i]+v4[i])/6;v[i]+=h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;
    }
   }
   complex<double> c{},d{};
   for(int r=0;r<5;r++){
    c+=complex<double>(x[r],-v[r]/sqrt(1.3));d+=x[r]*polar(1.,-B*r);
   }
   printf("%.16g %.16g\n",arg(c),arg(d));
  }
 }
}
