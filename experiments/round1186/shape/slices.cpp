// Reduced radial r*(X-1) with odd extension and R1109 centered stencil.
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
using namespace std;
int main(int argc,char**argv){
 int K=atoi(argv[1]); double dt=.05,h=2./3,W=atof(argv[2]),A=.009208151015845567*atof(argv[3]),m=sqrt((2-2*cos(2*K*M_PI/5))/8);
 int N=lround(4800/h),M=N+1,stride=lround(1/dt),sensor=lround(10/h);
 vector<double> a(M*5),b(M*5),u(M*5),ir(M);
 for(int i=1;i<M;i++)ir[i]=1/(i*h);
 for(int k=0;k<5;k++){
  double theta=2*K*M_PI*k/5+(K==2?M_PI/7:0.);
  for(int i=1;i<N-1;i++){
   double r=h*i,G=A*r*exp(-.5*r*r/W/W);
   a[k*M+i]=G*cos(theta); b[k*M+i]=G*m*sin(theta);
  }
 }
 for(int t=0;t<=480*stride;t++){
  for(int k=0;k<5;k++)for(int i=1;i<N-1;i++){double x=a[k*M+i];u[k*M+i]=x*(2+x*ir[i]);}
  if(t==200*stride||t==320*stride||t==480*stride){
   for(int k=0;k<5;k++)fwrite(a.data()+k*M,8,210,stdout);
  }
  double r[10]={};
  for(int k=0;k<5;k++){
   auto q=&a[k*M],p=&b[k*M],F=&u[k*M],f=&u[((k+4)%5)*M],g=&u[((k+1)%5)*M];
   auto step=[&](int i){
    double acc=(16*(q[i-1]+q[i+1])-30*q[i]-(i==1?-q[1]:q[i-2])-q[i+2])/(12*h*h)-(1+q[i]*ir[i])*(2*F[i]-f[i]-g[i])/16;
    p[i]=!t?q[i]+dt*(p[i]+.5*dt*acc):2*q[i]-p[i]+dt*dt*acc;
   };
   if(t%stride==0){
    double prev=p[sensor];
    step(sensor);
    double vel=t?(p[sensor]-prev)/(2*dt):prev;
    p[sensor]=prev;
    double x=q[sensor]*.02,y=vel*.02;
    for(int l=0;l<2;l++){
     double c=cos(2*M_PI*(l+1)*k/5),s=-sin(2*M_PI*(l+1)*k/5);
     r[5*l]+=x*c;r[5*l+1]+=x*s;r[5*l+2]+=y*c;r[5*l+3]+=y*s;
    }
    r[4]+=x;r[9]+=y;
   }
   step(1);for(int i=2;i<N-1;i++)step(i);
  }
  
  a.swap(b);
 }
}
