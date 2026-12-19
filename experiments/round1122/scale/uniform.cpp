#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),W=atof(argv[3]),s=atof(argv[4]),a=atof(argv[5]);
 int n=round(9600/h)+2,K=round(1/dt);
 vector<double> x(5*n),y(5*n),u(5*n),g(n);
 double B=1+a;
 int mode=atoi(argv[6]);
 double m=sqrt((2-2*cos(2*M_PI/5))/8)*(mode==0?1:B);
 if(mode==2)W/=B;
 if(mode==3){W/=B;h/=B;dt/=B;}
 for(int i=0;i<n;i++){
  double r=i*h;
  double A=(mode>=2?B:1)*.009208151015845567*exp(-.5*r*r/(W*W));
  g[i]=i?1./i:0.;
  for(int k=0;k<5;k++){x[k*n+i]=a+A*cos(2*M_PI*k/5); y[k*n+i]=m*A*sin(2*M_PI*k/5);}
 }
 for(int t=0;t<=8000*K;t++){
  if(t%K==0){
   printf("%d",t/K);
   for(double R:{10.,10./B})for(int k=0;k<5;k++){
    double r=R/h,val=0;int b=floor(r)-3;
    for(int i=b;i<b+8;i++){
      double w=1;for(int j=b;j<b+8;j++)if(j!=i)w*=(r-j)/(i-j);
      val+=w*x[k*n+i];
    }
    printf(" %.16g",val);
   }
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
