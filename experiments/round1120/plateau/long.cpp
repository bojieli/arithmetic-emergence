#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),W=atof(argv[3]),s=atof(argv[4]),a=atof(argv[5]);
 int n=round(17600/h)+2,K=round(1/dt);
 vector<double> x(5*n),y(5*n),u(5*n),g(n);
 auto f=[&](double r){return .5*a*erfc((2200-r)/(sqrt(2.)*s));};
 auto F=[&](double r){double z=(r-2200)/s;return (r-2200)*f(r)+a*s*exp(-.5*z*z)/sqrt(2*M_PI);};
 double m=sqrt((2-2*cos(2*M_PI/5))/8);
 for(int i=0;i<n;i++){
  double r=i*h,b=i?(F(r)-F(-r))/(2*r):f(0);
  double p=i?(f(r)-f(-r))/(2*r):a*exp(-.5*pow(2200/s,2))/(sqrt(2*M_PI)*s);
  double A=argc>6?0:.009208151015845567*exp(-.5*r*r/(W*W));
  g[i]=i?1./i:0.;
  for(int k=0;k<5;k++){x[k*n+i]=b+A*cos(2*M_PI*k/5); y[k*n+i]=p+m*A*sin(2*M_PI*k/5);}
 }
 for(int t=0;t<=16024*K;t++){
  if(t%K==0){
   printf("%d",t/K);
   for(int k=0;k<5;k++)printf(" %.16g",x[k*n+lround(10/h)]);
   printf("\n");
  }
  for(int j=0;j<5*n;j++)u[j]=x[j]*(2+x[j]);
  for(int k=0;k<5;k++){
   auto v=x.data()+k*n,b=y.data()+k*n,q=u.data()+k*n,l=u.data()+((k+4)%5)*n,r=u.data()+((k+1)%5)*n;
   auto step=[&](int i,double lap){
    double acc=lap/(h*h)-(1+v[i])*(2*q[i]-l[i]-r[i])/16;
    b[i]=t?2*v[i]-b[i]+dt*dt*acc:v[i]+dt*(b[i]+.5*dt*acc);
   };
   step(0,6*(v[1]-v[0]));
   for(int i=1;i<n-1;i++)step(i,v[i+1]+v[i-1]-2*v[i]+g[i]*(v[i+1]-v[i-1]));
   b[n-1]=v[n-1];
  }
  x.swap(y);
 }
}
