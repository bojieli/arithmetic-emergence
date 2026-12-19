#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
using V=vector<double>;
int main(int argc,char**argv){
 double U=atof(argv[9]); int k=atoi(argv[1]),mix=atoi(argv[2]);double W=atof(argv[3]),A=atof(argv[4]),h=atof(argv[5]),dt=atof(argv[6]),a=atof(argv[7]),s=atof(argv[8]);
 int n=lround(9600/h)+1, stride=lround(1/dt),N=5*n;
 V x(N),b(N),v(N),u(N),force(N),r(n);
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
   x[j*n+i]=amp*cos(theta)+g;
   b[j*n+i]=amp*m*sin(theta)+.5*(f(R)-f(-R));
  }
 }
 for(int t=0;t<=8010*stride;t++){
  bool measure=t%(100*stride)==0;
  if(t%(stride/10)==0){
   double A=0,B=0;
   for(int j=0;j<5;j++){
    double phase=-2*M_PI*j*k/5;
    A+=x[j*n+lround(10/h)]*cos(phase)/50;
    B+=x[j*n+lround(10/h)]*sin(phase)/50;
   }
   if(!k)A=x[lround(10/h)]/10;
   fwrite(&A,8,1,stdout); fwrite(&B,8,1,stdout);
  }
  for(int j=0;j<5;j++){
   double *p=&x[j*n],*q=&u[j*n];
   for(int i=1;i<n;i++)q[i]=p[i]*(2+r[i]*p[i]);
  }
  for(int j=0;j<5;j++){
   auto p=&x[j*n],q=&b[j*n],l=&u[((j+3)%5)*n],z=&u[j*n],d=&u[((j+2)%5)*n];
   auto L=&u[((j+4)%5)*n],D=&u[((j+1)%5)*n]; auto step=[&](int i,double prev,double next){
    double lap=(16*(p[i+1]+p[i-1])-30*p[i]-prev-next)/(12*h*h);
    double F=.125*(U*(2*z[i]-l[i]-d[i])*((3-sqrt(5.))/2)+(1-U)*(2*z[i]-L[i]-D[i]));
    double acc=lap-.5*(1+p[i]*r[i])*F;
    double w=t?2*p[i]-q[i]+dt*dt*acc:p[i]+dt*(q[i]+.5*dt*acc);
    if(measure){v[j*n+i]=t?(w-q[i])/(2*dt):q[i];force[j*n+i]=F;}
    q[i]=w;
   };
   step(1,-p[1],p[3]);
   for(int i=2;i<n-2;i++)step(i,p[i-2],p[i+2]);
   q[n-2]=p[n-2];q[n-1]=p[n-1];
  }
  if(measure){
   double E=0,I=0,J=0,Q=0;
   auto bg=[&](double R){
    double time=t*dt;
    return .5*(F(time+R)-F(time-R));
   };
   vector<double> ana(n);
   for(int i=1;i<n;i++)ana[i]=bg(i*h);
   for(int i=1;i<n-2;i++){
    double R=i*h;
    auto restored=[&](int j){
     double x0=x[j*n+i]-ana[i];
     return x0*(2+x0*r[i]);
    };
    double dv=.5*(f(t*dt+R)-f(t*dt-R));
    double grad=(8*(ana[i+1]-ana[i-1])+(i==1?-ana[1]:ana[i-2])-ana[i+2])/(12*h)-r[i]*ana[i];
    double qr=0,qi=0,pr=0,pi=0;
    for(int j=0;j<5;j++){
     int p=j*n+i;
     double dr=(8*(x[p+1]-x[p-1])+(i==1?-x[p]:x[p-2])-x[p+2])/(12*h)-r[i]*x[p];
     dr-=grad;
     double energyV=.125*restored(j)*.125*(U*((3-sqrt(5.))/2)*(2*restored(j)-restored((j+2)%5)-restored((j+3)%5))+(1-U)*(2*restored(j)-restored((j+1)%5)-restored((j+4)%5)));
     double e=4*M_PI*h*.2*(.5*((v[p]-dv)*(v[p]-dv)+dr*dr)+energyV);
     E+=e;if(i*h<=100)I+=e;
     double th=-2*M_PI*j*k/5;
     qr+=x[p]*cos(th);qi+=x[p]*sin(th);pr+=v[p]*cos(th)/m;pi+=v[p]*sin(th)/m;
    }
    double q=qr*qr+qi*qi+pr*pr+pi*pi;J+=q;if(i*h<=100)Q+=q;
   }
   fprintf(stderr,"%d %.15g %.15g %.15g %.15g\n",t/stride,E,I,J,Q);
  }
  x.swap(b);
 }
}
