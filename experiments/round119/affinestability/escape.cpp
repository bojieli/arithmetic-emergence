#include <algorithm>
#include <cmath>
#include <cstdio>
#include <vector>
#include <array>
using namespace std;
constexpr double K=.20890894205034952,C=12*(1+K),dt=.04,A=84.79318771573914;
int mod(int i,int n){return (i%n+n)%n;}
void run(int W,double amp,double mean,double eps,double gam){
 const int n=100*W,V=n*5;
 auto id=[&](int x,int y,int t,int z){return (((mod(x,10)*10+mod(y,10))*W+mod(t,W))*5+mod(z,5));};
 vector<array<int,12>> adj(V);
 for(int x=0;x<10;x++)for(int y=0;y<10;y++)for(int t=0;t<W;t++)for(int z=0;z<5;z++){
 auto &a=adj[id(x,y,t,z)];int j=0;
 for(int k:{1,-1,5,-5}){a[j++]=id(x+k,y,t,z);a[j++]=id(x,y+k,t,z+k*x);a[j++]=id(x,y,t+k,z);}
 }
 double K1=K*eps*eps,H=1+K-K1,B=A+dt*A*(.2*log(A)-1-C);
 double f=log(A)*.2-.8,h=log(B)*.2-.8,eta=1+dt*f,g[]={2/(1+eta),2*eta/(1+eta),2*eta/(1+eta),2/(1+eta)};
 vector<double> u(V,mean*g[0]),p(V),m(n),s(n),b(n),bp(n),v(V),r(n),F(V);
 int c=id(5,5,W/2,0);u[c]+=amp;u[c+1]-=amp;p=u;
 auto L=[&](const vector<double>&x,int i,int q){double l=0;for(int k=0;k<12;k++)l+=(k<6?K1:H)*(x[i/q]-x[adj[i][k]/q]);return l;};
 double current=mean*g[0],cum=0,err=0,maxpeak=0,early=0,late=0;int te=0,tl=0;
 for(int t=0;t<30000;t++){
  for(int j=0;j<n;j++){double w=0;for(int i=j*5;i<j*5+5;i++)w+=u[i];m[j]=.2*w;}
  for(int j=0;j<n;j++){
   s[j]=m[j]-L(m,5*j,5)/C;
   double a=1/sqrt(eps*eps+s[j]*s[j]);b[j]=s[j]*a;bp[j]=eps*eps*a*a*a;
   for(int i=j*5;i<j*5+5;i++)v[i]=u[i]-m[j]+s[j];
  }
  double source=0;
  for(int j=0;j<n;j++){
   double R=0,Q=0;
   for(int i=j*5;i<j*5+5;i++){
    double e=0,d=0;
    for(int k=0;k<12;k++){
     int l=adj[i][k]; double z=v[i]-v[l],a=z*(k<6?K1:H);e+=z*a;d+=a*(b[j]+b[l/5]);
    }
    F[i]=d;Q+=d;R+=.5*e*bp[j];
   }
   source+=R;r[j]=.2*(R+Q);for(int i=j*5;i<j*5+5;i++)F[i]-=.2*Q;
  }
  double sum=0,peak=0;
  for(int j=0;j<n;j++){
   double l=r[j]-L(r,j*5,5)/C;
   for(int i=j*5;i<j*5+5;i++){
    p[i]=2*u[i]-p[i]+dt*((t%4==0||t%4==3?f:h)*u[i]-L(u,i,1)+gam*(l+F[i]));
    sum+=p[i];peak=max(peak,abs(p[i]));
   }
  }
  maxpeak=max(maxpeak,peak);
  double Wn=g[t%4]*sum/V-g[(t+1)%4]*current;
  cum+=dt*gam*g[t%4]*source/V;err=max(err,abs(Wn-cum));current=sum/V;
  double local=abs(p[c]-p[c+1])*.5;
  if(t<100&&local>early){early=local;te=t+1;}
  if(t>=100&&local>late){late=local;tl=t+1;}
  if(peak>1||t==29999){
   printf("%d %.2g %.2g %.3g %.3g %d %.9g %.9g %.8g %.3g %.6g %d %.6g %d\n",W,amp,mean,eps,gam,t+1,maxpeak,current,cum,err,early,te,late,tl);
   fflush(stdout);break;
  }
  u.swap(p);
 }
}
int main(){
 puts("W amp offset eps gamma tick peak mean sum_source balance_error early_local early_tick late_local late_tick");
 run(10,.4,0,1,.001);run(10,.2,0,1,.001);run(10,.4,.25,1,.001);run(10,.4,-.25,1,.001);run(20,.4,0,1,.001);run(10,.4,0,.125,.001);run(10,.4,0,1,0);run(10,0,.25,1,.001);
}
