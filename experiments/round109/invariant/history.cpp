#include <cmath>
#include <vector>
#include <array>
#include <cstdio>
#include <algorithm>
#include <cstdlib>
using namespace std;
using F=vector<double>;
const double K=.20890894205034952,C=12*(1+K),A=84.79318771573914,h=.04,tau=2*acos(-1.);
double force(double u){return u*(.2*log(max(1e-50,abs(u)))-1);}
double pot(double u){return u*u*(.55-.1*log(max(1e-50,abs(u))));}
struct Sum{
 double v=0,r=0;
 void add(double d){double y=d-r,n=v+y;r=(n-v)-y;v=n;}
};
int main(int argc,char**argv){
 int L=atoi(argv[1]),q=atoi(argv[2]),steps=atoi(argv[3]),N=5*L,V=N*1000;
 double e=atof(argv[4]),g=atof(argv[5]),scale=10./N;
 auto index=[&](int x,int y,int j){return ((x%10)*100+(y%100))*N+(j+100*N)%N;};
 vector<array<int,6>> edges(V);
 F checker(V),co(N),si(N);
 for(int i=0;i<V;i++){
  int x=i/N/100,y=i/N%100,j=i%N;
  int k=0;
  for(int d:{1,5}){
   edges[i][k++]=index(x+d,y,j);edges[i][k++]=index(x,y+d,j-q*x*L*d);edges[i][k++]=index(x,y,j+d);}
  checker[i]=(x+y+j)%2?-1:1;
  co[j]=cos(tau*j/L);si[j]=-sin(tau*j/L);
 }
 auto lap=[&](const F&u,F&v,bool sum=false){
  Sum E;
  fill(v.begin(),v.end(),0.);
  for(int i=0;i<V;i++)for(int k=0;k<6;k++){
   int j=edges[i][k];double d=u[i]-u[j],r=(k<3?K:1)*d;
   v[i]+=r;v[j]-=r;if(sum)E.add(r*d);
  }return E.v;
 };
 auto mean=[&](const F&u,F&p){for(int b=0;b<V;b+=N)for(int j=b;j<b+L;j++){
   double r=0;
   for(int i=j;i<j+N;i+=L)r+=u[i];
   for(int i=j;i<j+N;i+=L)p[i]=r/5;
 }};
 int dy[5]={10,6,2,-2,-6};
 for(int a=-1;a<5;a++)for(int b=-1;b<5;b++){
  double H=0,bg=A,prev=A;
  F u(V),past(V),p(V),v(V),s(V),lv(V),d(V),tv(V),r(V),l(V);
  for(int x=0;x<10;x++)for(int j=0;j<N;j++){
   if(x%5==a)u[index(x,12,j)]=e*cos(tau*(4*j%N)/N);
   if(b>=0)u[index(x,12+dy[b],j)]=e*cos(tau*(3*j%N)/N);
  }
  for(int t=0;t<=steps;t++){
   mean(u,p);lap(p,s);
   for(int i=0;i<V;i++){v[i]=u[i]-p[i];s[i]=p[i]-s[i]/C;tv[i]=s[i]*v[i];}
   double J=scale*g*h*lap(v,lv,true);
   Sum U,X,Y,E;
   for(int i=0;i<V;i++){
    U.add(u[i]);d[i]=v[i]*lv[i];
    if(t==1){X.add(co[i%N]*d[i]);Y.add(si[i%N]*d[i]);}
    if(!t&&u[i])E.add(.5*u[i]*u[i]/h+pot(checker[i]*A+u[i])-pot(A)-g*s[i]*d[i]);
   }
   if(!t)H=scale*(.5*lap(u,l,true)+E.v);
   double factor=2*scale*g*h*(1-4*(K*pow(sin(tau*.5/L),2)+pow(sin(tau*2.5/L),2))/C);
   printf("%d %d %d %.17g %.17g %.17g %.17g %.17g\n",a,b,t,J,U.v*scale,H,X.v*factor,Y.v*factor);
   if(t==steps)break;
   mean(d,p);lap(p,d);lap(tv,r);lap(u,l);
   for(int i=0;i<V;i++){
    double m=checker[i]*bg;
    double delta=u[i]?force(m+u[i])-force(m):0;
    past[i]=2*u[i]-past[i]+h*(delta-l[i]+g*(p[i]-d[i]/C+s[i]*lv[i]+r[i]));
   }
   double next=2*bg-prev+h*(force(bg)-C*bg);prev=bg;bg=next;
   swap(u,past);
  }
 }
}
