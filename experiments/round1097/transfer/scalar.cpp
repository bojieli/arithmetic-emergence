#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 const double mu=.172745751406263, h=2,dt=.2;
 double onset=atof(argv[1]), Q=atof(argv[2])/(4*acos(-1.)),pdot=atof(argv[3]);
 int N=lround((onset+400)/h);
 vector<double>x(N+3),y(N+3),D(N+3),fac(N+3),a(N+3);
 for(int i=1;i<=N;i++){
   double r=i*h;
   D[i]=20./r/r+mu*pow(1.-Q/r,2);
   a[i]=.25*dt*pow(max(0.,(r-onset)/400),3);
   fac[i]=1./(1.+a[i]);
   x[i]=r<260?r*pow(r/30,4)*exp(-.5*r*r/(25*25)):0.;
   y[i]=x[i]-dt*pdot*x[i];
 }
 for(int it=0;it<=600000;it++){
  if(it%10==0)for(int i=1;i<=6;i++)fwrite(&x[20*i],8,1,stdout);
  x[N+1]=x[N];x[N+2]=x[N-1];
  auto step=[&](int i){
    double acc=(16*(x[i+1]+x[i-1])-30*x[i]-x[i+2]-(i==1?-x[1]:x[i-2]))/(12*h*h)-D[i]*x[i];
    if(it==0)y[i]+=.5*dt*dt*acc;
    y[i]=(2*x[i]-(1-a[i])*y[i]+dt*dt*acc)*fac[i];
  };
  step(1);for(int i=2;i<=N;i++)step(i);x.swap(y);
 }
}
