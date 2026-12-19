#include <array>
#include <cmath>
#include <iostream>
#include <iomanip>
using namespace std;
using R=long double;
using Vec=array<R,50>;
constexpr R K=.20890894205034952L,C=12*(1+K),A=84.79318771573914L,B=35.209983648649875L;
const R U[]={A,B,-B,-A,-A,-B,B,A};
int id(int x,int z,int s){return (s*5+(x+5)%5)*5+(z+5)%5;}
R avg(const Vec& x,int i){R z=0;for(int j=i;j<i+5;j++)z+=x[j];return z/5;}
struct Edge{int j;R h;};
struct Tile{
 array<array<Edge,5>,50> edges;
 R eps;
 Tile(R e):eps(e){
  R k=K*e*e;
  for(int s=0;s<2;s++)for(int x=0;x<5;x++)for(int z=0;z<5;z++){
   int i=id(x,z,s);
   edges[i]={{{id(x+1,z,1-s),k},{id(x-1,z,1-s),k},{id(x,z+x,1-s),k},{id(x,z-x,1-s),k},{id(x,z,1-s),6*(1+K-k)+2*k}}};
  }
 }
 R L(const Vec& x,int i){
  R y=0;
  for(auto p:edges[i])y+=p.h*(x[i]-x[p.j]);
  return y;
 }
 void run(int caseid,R g,int n,R d,R e0,const Vec& f){
  Vec u,v,w,p,S,b,t,m;
  R norm=0;
  for(int i=0;i<50;i++){
   R a=f[i]*eps;
   R av=avg(f,i/5*5),sq=0;
   for(int j=i/5*5;j<i/5*5+5;j++)sq+=.2L*f[j]*f[j];
   R e1=2-e0;
   R c0=e0*av/sqrtl(1+e0*e0*av*av),c1=e1*av/sqrtl(1+e1*e1*av*av);
   R a0=C+.8L-.2L*logl(A)-25-2*g*C*c0,a1=C+.8L-.2L*logl(B)-75-2*g*C*c1;
   R dc=(a1*.1L*e0*e0/A-25*.1L*e1*e1/B)/(a0*a1-625);
   R lift=d*sq+dc*(f[i]*f[i]-sq);
   u[i]=v[i]=a*e0+(i>=25?-1:1)*lift*eps*eps;
   norm+=f[i]*f[i];
  }
  R source=0;
  for(int j=0;j<n;j++){
   for(int i=0;i<50;i+=5){
    R a=avg(u,i);
    for(int k=i;k<i+5;k++)p[k]=a,w[k]=u[k]-a;
   }
   for(int i=0;i<50;i+=5){
    R a=p[i]-L(p,i)/C;
    for(int k=i;k<i+5;k++){S[k]=a;w[k]+=a;}
   }
   for(int i=0;i<50;i+=5){
    R a=S[i];
    R h=1/sqrtl(eps*eps+a*a);
    R sum=0;
    for(int k=i;k<i+5;k++){
     b[k]=a*h;
     for(auto l:edges[k])sum+=l.h*(w[k]-w[l.j])*(w[k]-w[l.j]);
    }
    for(int k=i;k<i+5;k++)m[k]=.1L*sum*h*h*h*eps*eps;
   }
   Vec pb;
   for(int i=0;i<50;i+=5){
    for(int k=i;k<i+5;k++){
     t[k]=0;
     for(auto l:edges[k])t[k]+=l.h*(b[k]+b[l.j])*(w[k]-w[l.j]);
    }
    R a=avg(t,i);
    for(int k=i;k<i+5;k++)pb[k]=a;
   }
   R fp=-.8L+.2L*logl(fabsl(U[j%8]));
   for(int i=0;i<50;i++){
    R bg=(i>=25?-1:1)*U[j%8],a=u[i];
    R nl=.2L*((bg+a)*log1pl(a/bg)-a);
    R edge=m[i]-L(m,i)/C;
    edge+=t[i]-L(pb,i)/C;
    v[i]=2*a-v[i]+.04L*(-L(u,i)+fp*a+nl+g*edge);
    source+=m[i]/50;
   }
   swap(v,u);
  }
  R neut=0,proj=0;
  for(int i=0;i<50;i++){
   R a=.5L*(u[i]+v[i])/(eps*e0);
   neut+=a/50;proj+=a*f[i]/norm;
  }
  cout<<caseid<<" "<<eps<<" "<<g<<" "<<n<<" "<<neut<<" "<<proj<<" "<<source/n/powl(eps,4)<<"\n";
 }
};
int main(){
 cout<<setprecision(21);
 int caseid;R eps,d,e0,g;int steps;
 Vec f;
 while(cin>>caseid>>eps>>g>>steps>>d>>e0){
  for(auto& a:f)cin>>a;
  Tile(eps).run(caseid,g,steps,d,e0,f);
 }
}
