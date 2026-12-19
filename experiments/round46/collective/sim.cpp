#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
using C=complex<double>;
using Field=array<C,3>;

const double tau=.2, PI=acos(-1.);
array<double,3> K{0,1.0335520108566278,4};
void run(int m,int l,int count,int seed,int T=24){
 int N=m*m*5*l;
 auto ix=[&](int x,int y,int z,int w){return ((((x+m)%m*m+(y+m)%m)*5+(z+2*m)%5)*l+(w+l)%l);};
 vector<array<int,6>> graph(N);
 vector<array<double,3>> mode(N);
 array<double,3> norm{};
 double f[5]={1,1,1,1,1};
 for(int t=0;t<150;t++){
  double g[5];for(int i=0;i<5;i++)g[i]=f[(i+1)%5]+f[(i+4)%5]+(4+2*cos(2*PI*i/5))*f[i];
  for(int i=0;i<5;i++)f[i]=g[i]/g[0];
 }
 for(int x=0;x<m;x++)for(int y=0;y<m;y++)for(int z=0;z<5;z++)for(int w=0;w<l;w++){
  int i=ix(x,y,z,w);
  graph[i]={ix(x-1,y,z,w),ix(x+1,y,z,w),ix(x,y-1,z-x,w),ix(x,y+1,z+x,w),ix(x,y,z,w-1),ix(x,y,z,w+1)};
  mode[i]={1.,f[x%5]*sin(2*PI*z/5),x%2?-1.:1.};
  for(int k=0;k<3;k++)norm[k]+=mode[i][k]*mode[i][k];
 }
 vector<double> u(N,.5),p;
 mt19937 rng(seed);vector<int> order(N);iota(order.begin(),order.end(),0);
 for(int i=0;i<count;i++){int j=i+rng()%(N-i);swap(order[i],order[j]);u[order[i]]=2.;}
 p=u;
 double b=.5,bp=b,r0=.8-.1*log(.25);
 vector<Field> prev(N),v(N);
 Field h,old,add,olda,fix,oldf;
 for(int k=0;k<3;k++){
  h[k]=add[k]=fix[k]=1.;old[k]=olda[k]=oldf[k]=polar(1.,-2*asin(.1*sqrt(K[k]+r0)));
  for(int i=0;i<N;i++){v[i][k]=mode[i][k];prev[i][k]=mode[i][k]*old[k];}
 }
 double minabs=.5,maxamp=.5;
 for(int t=1;t<=T;t++){
  double r=.8-.1*log(b*b),s=0;
  Field detector{};array<double,3> total{};
  for(int i=0;i<N;i++){
   auto &row=graph[i];double x=u[i],z=log(x*x),mass=.8-.1*z;
   minabs=min(minabs,abs(x));maxamp=max(maxamp,abs(x));
   s+=mass;
   double a=0;for(int j:row)a+=u[j];
   p[i]=2*x-p[i]+.04*(a-7*x+.1*x*z);
   for(int k=0;k<3;k++){
    C w=0;for(int j:row)w+=v[j][k];
    C q=2.*v[i][k]-prev[i][k]+.04*(w-(6+mass)*v[i][k]);
    prev[i][k]=q;detector[k]+=q*mode[i][k];total[k]+=std::norm(q);
   }
  }
  s/=N;
  swap(prev,v);swap(p,u);
  auto advance=[](C &x,C &z,double mass){C y=(2-.04*mass)*x-z;z=x;x=y;};
  for(int k=0;k<3;k++){
   advance(h[k],old[k],r+K[k]);advance(add[k],olda[k],s+K[k]);advance(fix[k],oldf[k],s/r*(r+K[k]));
   auto q=detector[k]/norm[k];
   cout<<m<<" "<<l<<" "<<count<<" "<<seed<<" "<<t<<" "<<k<<" "<<s<<" "<<r<<" "<<minabs<<" "<<maxamp<<" "<<sqrt(total[k]/norm[k])<<" "<<std::norm(q)*norm[k]/total[k]<<" ";
   for(auto c:{q,h[k],add[k],fix[k]})cout<<c.real()<<" "<<c.imag()<<" ";
   cout<<"\n";
  }
  double bn=2*b-bp+.04*(-b+.1*b*log(b*b));bp=b;b=bn;
 }
}
int main(){
 cout.precision(16);
 for(int side:{10,20,30,40}){
  int l=side,N=side*side*5*l;
  for(int seed=1;seed<=8;seed++){
    run(side,l,N/10,seed,seed==1 && side<=20?192:24);
    if(side>10)run(side,l,500,seed);
  }
 }
 run(10,10,0,100);
 run(10,10,5000,100);
}
