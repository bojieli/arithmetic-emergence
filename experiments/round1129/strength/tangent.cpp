#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
using V=vector<double>;
int main(int argc,char**argv){
 int k=atoi(argv[1]),mix=atoi(argv[2]);double W=atof(argv[3]),A=atof(argv[4]),h=atof(argv[5]),dt=atof(argv[6]),a=atof(argv[7]),s=atof(argv[8]);
 int n=lround(9600/h)+1, stride=lround(1/dt),N=5*n;
 int strideGraph=atoi(argv[9]);double scale=strideGraph==1?1.:(3-sqrt(5.))/2; V y(N),c(N),dy(N); V x(N),b(N),v(N),u(N),force(N),r(n);
 double m=k?sqrt((2-2*cos(2*M_PI*k/5))/8):1;
 auto f=[&](double q){return a*.5*erfc((2200-q)/(s*sqrt(2.)));};
 auto F=[&](double q){double z=(q-2200)/s;return (q-2200)*f(q)+a*s*exp(-.5*z*z)/sqrt(2*M_PI);};
 for(int i=1;i<n;i++){
  double R=h*i;r[i]=1/R;
  auto G=[&](double w){return exp(-.5*pow(R/w,2));};
  double amp=A*R*(mix?.6*G(.75*W)+.4*G(1.25*W):G(W));
  double g=.5*(F(R)-F(-R));
  for(int j=0;j<5;j++){
   double theta=2*M_PI*j*k/5;
   x[j*n+i]=amp*cos(theta);y[j*n+i]=g;
   b[j*n+i]=amp*m*sin(theta);c[j*n+i]=.5*(f(R)-f(-R));
  }
 }
 for(int t=0;t<=8010*stride;t++){
  bool measure=t%(100*stride)==0;
  if(t%(stride/10)==0){
   double A=0,B=0,C=0,D=0;
   for(int j=0;j<5;j++){
    double phase=-2*M_PI*j*k/5;
    C+=y[j*n+lround(10/h)]*cos(phase)/50; D+=y[j*n+lround(10/h)]*sin(phase)/50; A+=x[j*n+lround(10/h)]*cos(phase)/50;
    B+=x[j*n+lround(10/h)]*sin(phase)/50;
   }
   if(!k)A=x[lround(10/h)]/10;
   fwrite(&A,8,1,stdout); fwrite(&B,8,1,stdout);fwrite(&C,8,1,stdout);fwrite(&D,8,1,stdout);
  }
  for(int j=0;j<5;j++){
   double *p=&x[j*n],*q=&u[j*n];
   for(int i=1;i<n;i++){q[i]=p[i]*(2+r[i]*p[i]);dy[j*n+i]=2*(1+r[i]*p[i])*y[j*n+i];}
  }
  for(int j=0;j<5;j++){
   auto p=&x[j*n],q=&b[j*n],l=&u[((j+5-strideGraph)%5)*n],z=&u[j*n],d=&u[((j+strideGraph)%5)*n];
   auto Y=&y[j*n],C=&c[j*n],L=&dy[((j+5-strideGraph)%5)*n],Z=&dy[j*n],D=&dy[((j+strideGraph)%5)*n];
   auto step=[&](int i,double prev,double next){
    double lap=(16*(p[i+1]+p[i-1])-30*p[i]-prev-next)/(12*h*h);
    double F=(2*z[i]-l[i]-d[i])*.125*scale;
    double dF=(2*Z[i]-L[i]-D[i])*.125*scale;
    double dlap=(16*(Y[i+1]+Y[i-1])-30*Y[i]-(i==1?-Y[1]:Y[i-2])-Y[i+2])/(12*h*h);
    double da=dlap-.5*((1+p[i]*r[i])*dF+Y[i]*r[i]*F);
    C[i]=t?2*Y[i]-C[i]+dt*dt*da:Y[i]+dt*(C[i]+.5*dt*da);
    double acc=lap-.5*(1+p[i]*r[i])*F;
    double w=t?2*p[i]-q[i]+dt*dt*acc:p[i]+dt*(q[i]+.5*dt*acc);
    if(measure){v[j*n+i]=t?(w-q[i])/(2*dt):q[i];force[j*n+i]=F;}
    q[i]=w;
   };
   step(1,-p[1],p[3]);
   for(int i=2;i<n-2;i++)step(i,p[i-2],p[i+2]);
   C[n-2]=Y[n-2];C[n-1]=Y[n-1];q[n-2]=p[n-2];q[n-1]=p[n-1];
  }
  x.swap(b); y.swap(c);
 }
}
