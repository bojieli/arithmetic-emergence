#include "../../round207/echo/tile.inc"
#include <vector>
#include <algorithm>
#include <cassert>
constexpr double e=.125,k=K/64,w=1+K-k,gam=.032;
using Field=vector<double>;
struct Link{int a,b,c;};
struct Box {
 int L,m,N;
 vector<array<Link,6>> adj;
 int id(int x,int y,int z){return (x*m+y)*m+z;}
 int fold(int x,int n){int u=(x+n)%n;return min(u,n-u);}
 Box(int l):L(l),m(l/2+1),N((l+1)*m*m),adj(N){
  for(int x=0;x<=L;x++)for(int y=0;y<m;y++)for(int z=0;z<m;z++){
   auto& row=adj[id(x,y,z)];
   for(int h=0;h<6;h++){
    int s=h%2?-1:1;
    auto f=[&](int n){return id(fold(x+(h/2==0)*s*n,2*L),fold(y+(h/2==1)*s*n,L),fold(z+(h/2==2)*s*n,L));};
    row[h]={f(1),f(4),f(5)};
   }
  }
 }
 double lap(const Field&u,int i)const{
  double v=0;
  for(auto l:adj[i])v+=k*(u[i]-u[l.a])+w*(u[i]-u[l.c]);
  return v;
 }
 void run(double amp,bool half){
  Field u(N),p(N),v(N),B(N),D(N),src(N);
  u[0]=amp?amp:1.;
  cout<<L<<" "<<amp<<" "<<half;
  for(int n=0;n<=160;n++){
   cout<<" "<<u[0]/(amp?amp:1.);
   if(n==160)break;
   double a=g[n%4],b=g[(n+1)%4];
   if(amp){
    for(int i=0;i<N;i++){
     assert(abs(e*a*u[i])<1);
     v[i]=u[i]-lap(u,i)/C;
     double t=a*v[i],f=1/sqrt(1+t*t);
     B[i]=t*f;D[i]=a*f*f*f;
    }
    for(int i=0;i<N;i++){
     double z=0,h=0;
     for(auto l:adj[i]){
      double m=v[i]-v[l.a],n=v[i]-v[l.b];
      z+=.8*(B[i]+B[l.a])*m+.2*(B[i]+B[l.b])*n;
      h+=.8*m*m+.2*n*n;
     }
     double t=a*v[i];
     src[i]=gam*k*(z+.5*D[i]*h)-e*e*e*e*t*t*t*t*t/a;
    }
   }
   for(int i=0;i<N;i++)p[i]+=.04*(n==0&&half?.5:1.)*a*a*(-lap(u,i)+(amp?src[i]-lap(src,i)/C:0.));
   for(int i=0;i<N;i++)u[i]+=p[i]/(a*b);
  }
  cout<<"\n";
 }
};
int main(){
 cout<<setprecision(17);
 for(int L:{10,80}){
  Box b(L);
  for(double a:{0.,.01,.47})b.run(a,false);
  if(L==80)for(double a:{0.,.01,.47})b.run(a,true);
 }
}
