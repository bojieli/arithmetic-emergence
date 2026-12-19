#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
using namespace std;
constexpr int N=625;
using V=array<double,N>;
double K=.20890894205034952,C=12*(1+K),U=84.79318771573914,V1=35.209983648649875;
double tau=2*acos(-1.);
int id(int x,int y,int t,int z){return ((((x+5)%5*5+(y+5)%5)*5+(t+5)%5)*5+(z+10)%5);}
int main(){
 int a,b,q,d;double gamma,amp,phase;
 while(scanf("%d%d%d%d%lf%lf%lf",&a,&b,&q,&d,&gamma,&amp,&phase)==7){
  double eps=1./d,k=K*eps*eps;
  V u{},p{},s,v,r,h,B,M,F,mean,ds;
  array<array<int,6>,N> edge;
  for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int t=0;t<5;t++)for(int z=0;z<5;z++){
   int i=id(x,y,t,z);
   u[i]=p[i]=amp*((a==x&&y==0)*cos(tau*z/5)+(b==y)*cos(tau*((z+t)%5)/5+phase));
   edge[i]={id(x+1,y,t,z),id(x-1,y,t,z),id(x,y+1,t,z+q*x),id(x,y-1,t,z-q*x),id(x,y,t+1,z),id(x,y,t-1,z)};
  }
  auto avg=[](const V&x,V&m){for(int i=0;i<N;i+=5){double c=0;for(int j=i;j<i+5;j++)c+=x[j];for(int j=i;j<i+5;j++)m[j]=.2*c;}};
  auto L=[&](const V&x,int i){double l=0;for(int j:edge[i])l+=x[i]-x[j];return k*l;};
  double peak=0;
  for(int n=0;n<=16*d;n++){
   for(double t:u)peak=max(peak,abs(t)*eps);
   if(n==d||n==2*d||n==4*d||n==8*d||n==16*d){
    double f[5]={},J[2]={};
    for(int i=0;i<N;i+=5){
     for(int j=0;j<5;j++)f[(i/5)%5]+=u[i+j]/125;
     for(int m=1;m<3;m++){
      double x=0,y=0;
      for(int j=0;j<5;j++){x+=u[i+j]*cos(tau*j*m/5);y+=u[i+j]*sin(tau*j*m/5);}
      J[m-1]+=x*x+y*y;
     }
    }
    printf("%d %.17g %.17g %.17g",n,peak,J[0],J[1]);
    for(double y:f)printf(" %.17g",y);puts("");
   }
   if(n==16*d)break;
   avg(u,mean);
   for(int i=0;i<N;i++){double v0=L(mean,i)/C;s[i]=mean[i]-v0;v[i]=u[i]-v0;B[i]=s[i]/hypot(1.,s[i]);}
   for(int i=0;i<N;i++){
    double m=0,t=0;
    for(int j:edge[i]){double w=v[i]-v[j];m+=w*w;t+=(B[i]+B[j])*w;}
    F[i]=k*t;r[i]=F[i]+.5*k*m/pow(hypot(1.,s[i]),3);
   }
   avg(r,M);avg(F,h);
   double fp=.2*log((n%4==0||n%4==3)?U:V1)-.8;
   for(int i=0;i<N;i++)p[i]=2*u[i]-p[i]+.04*(fp*u[i]-L(u,i)+gamma*(M[i]-L(M,i)/C+F[i]-h[i]));
   p.swap(u);
  }
 }
}
