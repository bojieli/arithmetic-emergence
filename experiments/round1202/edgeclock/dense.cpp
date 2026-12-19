#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
const double B=.95,D=1/sqrt(8.),m=sqrt((2-2*cos(2*M_PI/5))/8),A=.009208151015845567;
int main(int argc,char**argv){
 double h=atof(argv[1]),factor=atof(argv[2]);int moving=atoi(argv[3]),mode=atoi(argv[4]),div=atoi(argv[5]);
 const int n=lround(320/h),N=n*5;double v=moving*sqrt(B/5),gamma=1/sqrt(1-v*v/B),om=.8/h,dt=h/div;
 vector<double>x(N),u(N),p(N),z(N),g(N),y(N),w(N),a(N),stress(N);
 for(int j=0;j<5;j++)for(int i=0;i<n;i++){
  int k=j*n+i;double X=(i-n/2)*h,phase=2*M_PI*j/5+gamma*v*m*X/B,env=A*factor*exp(-.5*gamma*gamma*X*X/144);
  x[k]=env*cos(phase);u[k]=env*gamma*m*sin(phase)+v*gamma*gamma*X/144*x[k];
 }
 auto calc=[&](bool init){
  for(int j=0;j<5;j++)for(int i=0;i<n;i++){
   int k=j*n+i,k1=(j+1)%5*n+i,k0=(j+4)%5*n+i;
   double q=x[k]*(2+x[k]),q1=x[k1]*(2+x[k1]),q0=x[k0]*(2+x[k0]);
   w[k]=D*(q1-q);
   a[k]=(1+x[k])*(q1+q0-2*q)/16;
   g[k]=(x[i+1==n?k+1-n:k+1]-x[k])/h;
  }
  if(mode)for(int j=0;j<5;j++)for(int i=0;i<n;i++){
   int k=j*n+i,k1=(j+1)%5*n+i;
   double F=.5*D*(g[k1]*g[k1]-g[k]*g[k]);
   if(init){
    if(mode!=2)z[k]=-F;
    if(mode==3)p[k]=-D*(g[k1]*(u[i+1==n?k1+1-n:k1+1]-u[k1])-g[k]*(u[i+1==n?k+1-n:k+1]-u[k]))/(h*om);
   }
   y[k]=z[k]+F;
  }
  for(int j=0;j<5;j++)for(int i=0;i<n;i++){
   int k=j*n+i,k0=(j+4)%5*n+i;
   stress[k]=g[k]*(B+D*(y[k0]-y[k]));
  }
  for(int k=0;k<N;k++)a[k]+=(stress[k]-stress[k%n==0?k+n-1:k-1])/h;
 };
 auto kick=[&](double d){for(int k=0;k<N;k++){u[k]+=d*a[k];p[k]-=om*d*y[k];}};
 auto drift=[&](double d){for(int k=0;k<N;k++){x[k]+=d*u[k];z[k]+=om*d*p[k];}};
 calc(true);
 double c1=1/(2-cbrt(2.)),c2=1-2*c1;
 for(int l=0;l<=lround(60/dt);l++){
  if(l%lround(.0625/dt)==0){
   double t=l*dt,rr[12]={t},s=n/2.+v*t/h,et=0,el=0;
   for(int j=0;j<5;j++){
    double X=0,U=0;
    for(int b=-4;b<=5;b++){
     double L=1;int I=int(s);
     for(int c=-4;c<=5;c++)if(c!=b)L*=(s-I-c)/(b-c);
     X+=L*x[j*n+I+b];U+=L*u[j*n+I+b];
    }
    rr[1]+=X*cos(2*M_PI*j/5)/5;rr[2]-=X*sin(2*M_PI*j/5)/5;
    rr[3]+=U*cos(2*M_PI*j/5)/5;rr[4]-=U*sin(2*M_PI*j/5)/5;
    for(int i=0;i<n;i++){
     int k=j*n+i;
     double e=.5*h*(u[k]*u[k]+B*g[k]*g[k]+.25*w[k]*w[k]+y[k]*y[k]+p[k]*p[k]);
     et+=e;el+=e*clamp((24-abs((i-s)*h))/h+.5,0.,1.);
     rr[7]+=h*y[k]*y[k];rr[8]+=h*p[k]*p[k];rr[9]=max(rr[9],abs(y[k]));rr[10]+=h*x[k]*x[k];rr[11]+=h*u[k]*u[k];
    }
   }
   rr[5]=et;rr[6]=el;fwrite(rr,8,12,stdout);
  }
  if(l==lround(60/dt))break;
  kick(.5*c1*dt);drift(c1*dt);calc(false);kick(.5*(c1+c2)*dt);drift(c2*dt);calc(false);kick(.5*(c1+c2)*dt);drift(c1*dt);calc(false);kick(.5*c1*dt);
 }
 fwrite(x.data(),8,N,stdout);fwrite(u.data(),8,N,stdout);
}
