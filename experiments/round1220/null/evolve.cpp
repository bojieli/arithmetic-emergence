#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
constexpr double B=.95;
int main(int argc,char**argv){
 double h=atof(argv[1]),r=atof(argv[2]);int tangent=atoi(argv[3]),d=atoi(argv[4]);
 double c=sqrt(B),dt=h/d,om=.8/h;int n=round(1280/h),N=4*n,steps=round(256/dt),stride=round(.25/dt);
 vector<double> q(N),p(N),a(N),z(N),b(N),y(N),rho(n),vel(n),ac(n),stress(n),g(n),positions(1025*3);
 if(fread(q.data(),8,N,stdin)!=N||fread(p.data(),8,N,stdin)!=N||fread(positions.data(),8,positions.size(),stdin)!=positions.size())return 1;
 double M[4];
 for(int k=0;k<4;k++)M[k]=sqrt((1-cos(2*M_PI*(k/2+1)/5))/4);
 auto S=[](double a){a=clamp(a,0.,1.);return a*a*a*(10+a*(-15+6*a));};
 auto G=[](double a){a=clamp(a,0.,1.);return 30*a*a*(1-a)*(1-a);};
 auto eval=[&](double t,bool init){
  if(init||!tangent)for(int i=0;i<n;i++){
   double s=(c*t-(i-n/2)*h-96)/64;
   rho[i]=1+(r-1)*(S(s)-S(s-6));
   if(init)vel[i]=c*(r-1)*(G(s)-G(s-6))/64;
  }
  if(tangent){
   for(int i=0;i<n;i++)g[i]=(rho[i==n-1?0:i+1]-rho[i])/h;
   for(int i=0;i<n;i++)ac[i]=B*(g[i]-g[i?i-1:n-1])/h;
  }
  for(int k=0;k<4;k++){
   auto x=q.data()+k*n,u=a.data()+k*n,Y=y.data()+k*n,Z=z.data()+k*n;
   double m=M[k];
   if(tangent){
    for(int i=0;i<n;i++){
     double l=(x[i==n-1?0:i+1]-x[i])/h;
     if(init)Z[i]=-m*g[i]*l;
     Y[i]=Z[i]+m*g[i]*l;
     stress[i]=B*l+m*g[i]*Y[i];
    }
    for(int i=0;i<n;i++)u[i]=(stress[i]-stress[i?i-1:n-1])/h-m*m*rho[i]*rho[i]*x[i];
   }else{
    for(int i=0;i<n;i++)u[i]=B/(h*h)*(x[i==n-1?0:i+1]-2*x[i]+x[i?i-1:n-1])-m*m*rho[i]*rho[i]*x[i];
   }
  }
 };
 auto kick=[&](double e){
  for(int i=0;i<N;i++)p[i]+=e*a[i];
  if(tangent){for(int i=0;i<N;i++)b[i]-=om*e*y[i];for(int i=0;i<n;i++)vel[i]+=e*ac[i];}
 };
 auto drift=[&](double e){
  for(int i=0;i<N;i++)q[i]+=e*p[i];
  if(tangent){for(int i=0;i<N;i++)z[i]+=om*e*b[i];for(int i=0;i<n;i++)rho[i]+=e*vel[i];}
 };
 auto readout=[&](int step){
  int it=step/stride;
  for(int j=0;j<3;j++){
   double x=positions[it*3+j]/h+n/2;int l=int(floor(x))-3;
   double X[5]={};
   for(int i=0;i<8;i++){double w=1;
    for(int k=0;k<8;k++)if(k!=i)w*=(x-l-k)/(i-k);
    for(int k=0;k<4;k++)X[k]+=w*q[k*n+i+l];
    X[4]+=w*rho[i+l];
   }
   fwrite(X,8,5,stdout);
  }
 };
 double alpha=1/(2-cbrt(2.));
 eval(0,true);readout(0);
 for(int l=1;l<=steps;l++){
  double t=(l-1)*dt;
  for(int j=0;j<3;j++){
   double D=dt*(j==1?1-2*alpha:alpha);
   kick(.5*D);drift(D);t+=D;eval(j==2?l*dt:t,false);kick(.5*D);
  }
  if(l%stride==0)readout(l);
 }
 fwrite(q.data(),8,N,stdout);fwrite(rho.data(),8,n,stdout);
}
