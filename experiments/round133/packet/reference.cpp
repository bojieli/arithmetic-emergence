#include <algorithm>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <vector>
#include <array>
using namespace std;
using V=vector<double>;
constexpr double pi=3.141592653589793,K=.20890894205034952,C=12*(1+K),h=.2,A=84.79318771573914,B=35.209983648649875;
int mod(int i,int n){return (i%n+n)%n;}
int main(){
 cout<<setprecision(17);
 int id,p,r,n,W,turns,top,T;
 double amp,ar,ai;
 while(cin>>id>>p>>r>>n>>W>>turns>>top>>T>>amp>>ar>>ai){
  int X=top?2*p:p,Y=top?2:1,N=X*Y*W*p;
  double eps=1./n,k=K*eps*eps,l=1+K-k,th=2*pi*r/p,ph=2*pi*turns/W;
  V cell(X),x(N),prev(N),m(N),v(N),b(N),d(N),grad(N),neutral(N),qt(N);
  for(auto &u:cell)cin>>u;
  vector<array<int,18>> adj(N);
  auto idx=[&](int i,int j,int w,int z){return ((mod(i,X)*Y+mod(j,Y))*W+mod(w,W))*p+mod(z,p);};
  double peak=0;
  for(int i=0;i<N;i++){
   int z=i%p,w=i/p%W,j=i/p/W%Y,a=i/p/W/Y;
   double g=amp*eps*cell[a]*(top&&(a+j+w)%2?-1:1),angle=th*z+ph*w;
   x[i]=g*cos(angle);prev[i]=g*(ar*cos(angle)-ai*sin(angle));
   peak=max({peak,abs(x[i]),abs(prev[i])});
   int t=0;
   for(int b:{1,-1,5,-5,4,-4}){
    adj[i][t++]=idx(a+b,j,w,z);adj[i][t++]=idx(a,j+b,w,z+a*b);adj[i][t++]=idx(a,j,w+b,z);
   }
  }
  auto L=[&](const V& a,int i){
   double y=0;for(int j=0;j<12;j++)y+=(j<6?k:l)*(a[i]-a[adj[i][j]]);
   return y;
  };
  auto avg=[&](const V& a,V& y){
   for(int i=0;i<N;i+=p){
    double v=0;for(int j=i;j<i+p;j++)v+=a[j];for(int j=i;j<i+p;j++)y[j]=v/p;
   }
  };
  double j0=0;
  for(int i=0;i<N;i++){
   int z=i%p,w=i/p%W,j=i/p/W%Y,a=i/p/W/Y;
   int f=r?idx(a,j,w,z+1):idx(a,j,w+1,z),b=r?idx(a,j,w,z-1):idx(a,j,w-1,z);
   j0-=x[i]*(prev[f]-prev[b])/(2*h*sin(r?th:ph+(top?pi:0)));
  }
  double g=2/(2+.04*(.2*log(A)-.8)),e[]={g,2-g,2-g,g};
  long double src=0,rest=0,wr=0;
  double amb=0;
  for(int t=0;t<T;t++){
   double f=.2*log(t%4==1||t%4==2?B:A)-.8;
   avg(x,m);
   for(int i=0;i<N;i++){
    double a=L(m,i)/C,S=m[i]-a,rho=1/hypot(eps,S);
    v[i]=x[i]-a;b[i]=S*rho;d[i]=eps*eps*rho*rho*rho;qt[i]=S*S*S*S*S;
   }
   for(int i=0;i<N;i++){
    double y=0,z=0;
    for(int j=0;j<12;j++){
     int q=adj[i][j<6?j:j+6];double c=j<6?.8*k:.2*k,a=v[i]-v[q];
     z+=.5*c*a*a;y+=c*(b[i]+b[q])*a;
    }
    d[i]=.001*d[i]*z;
    grad[i]=.001*y;
    src+=e[t%4]*d[i];rest+=e[t%4]*qt[i];
   }
   V tot(N);
   for(int i=0;i<N;i++)tot[i]=d[i]+grad[i]-qt[i];
   avg(tot,neutral);avg(grad,m);
   for(int i=0;i<N;i++){
    double a=neutral[i]-L(neutral,i)/C+grad[i]-m[i];
    prev[i]=2*x[i]-prev[i]+.04*(f*x[i]-L(x,i)+a);
    peak=max(peak,abs(prev[i]));
   }
   swap(prev,x);
  }
  for(int i=0;i<N;i++)wr+=(e[(T-1)%4]*x[i]-e[T%4]*prev[i])/.04;
  cout<<id<<" "<<j0/N<<" "<<double(src)/(N*T)<<" "<<double(rest)/(N*T)<<" "<<double(wr)/(N*T)<<" "<<peak<<"\n";
 }
}
