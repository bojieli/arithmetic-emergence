#include <algorithm>
#include <array>
#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <random>
#include <cassert>
using namespace std;
const int N=4500;
using V=vector<double>;
array<array<int,6>,N> g;
int idx(int x,int y,int z,int w){return (((x+10)%10*10+(y+10)%10)*5+(z+10)%5)*9+(w+9)%9;}
int calls=0,nmax=0,backs=0;
double residual=0;
double alpha=.1;
double potential(double x){return x?.5*alpha*x*x*(1.-2*log(abs(x))):0.;}
double deriv(double x){return x?-2*alpha*x*log(abs(x)):0.;}
double secant(double y,double z){
 if(y==-z)return 0;
 if(y==z)return deriv(y);
 double a=max(abs(y),abs(z)),r=min(abs(y),abs(z))/a;
 double t=(r-1)*(r+1);
 double f=r==0?1.:t==0?0.:1.-(r*r)*(r>.5?log1p(t):2*log(r))/t;
 return .5*alpha*(y+z)*(f-2*log(a));
}
double root(double b,double z){
 if(b==0 && z==0)return 0;
 assert(abs(b)<96 && abs(z)<=100);
 double y=b;
 for(int it=1;it<=30;it++){
  double next=b-.04*secant(y,z);
  nmax=max(nmax,it);
  if(abs(y-next)<=2.e-15*(abs(b)+abs(y)+abs(z))){
   y=next;
   double e=abs(y-b+.04*secant(y,z));
   residual=max(residual,e);
   return y;
  }
  y=next;
 }
 ++backs;
 double L=-100,R=100;
 for(int i=0;i<200;i++){
  y=(L+R)/2;
  if(y-b+.04*secant(y,z)>0)R=y;
  else L=y;
 }
 residual=max(residual,abs(y-b+.04*secant(y,z)));
 return y;
}
double K(const V &x,int i){
 double u=7*x[i];
 for(int j:g[i])u-=x[j];
 return u;
}
void step(V &y,const V &x,const V &z,bool dg){
 for(int i=0;i<N;i++){
  double b=2*x[i]-z[i]-.04*K(x,i);
  y[i]=dg?root(b,z[i]):b-.04*deriv(x[i]);
 }
}
double den(const V& y,const V &x,int i){
 double d=y[i]-x[i];
 return .5*(25*d*d+y[i]*K(x,i)+potential(x[i])+potential(y[i]));
}
void trial(int mode,bool dg,int T){
 mt19937 rand(42123);
 alpha=mode==3?0.:.1;
 V x(N),z(N),y(N);
 if(mode==0)x[0]=1.;
 else if(mode==1)x[0]=1e-3;
 else for(int i=0;i<N;i++){
  x[i]=.02*(2.*rand()/4294967296.-1.);
  z[i]=x[i]-.01*(2.*rand()/4294967296.-1.);
 }
 V x0=x,z0=z;
 double E0=0,ed=0,flux=0,peak=0,ret=0,one=0;
 nmax=backs=0;residual=0;
 vector<double> first(N,0.);
 vector<int> time(N,-1),strong(N,-1);
 for(int t=0;t<T;t++){
  step(y,x,z,dg);
  long double energy=0;
  for(int i=0;i<N;i++){
   if(x[i] && time[i]<0){time[i]=t;first[i]=x[i];}
   if(abs(x[i])>=1.e-8 && strong[i]<0)strong[i]=t;
   double fe=0;
   for(int j:g[i])fe+=.5*(x[i]*z[j]-z[i]*x[j]);
   double local=den(x,z,i);
   flux=max(flux,abs(den(y,x,i)-local-fe));
   energy+=local;
   peak=max(peak,abs(x[i]));
  }
  if(!t)E0=double(energy);
  ed=max(ed,abs(double(energy)/E0-1));
  if(t==0||t==15||t==T-1){
   V v(N);
   step(v,x,y,dg);
   for(int i=0;i<N;i++)one=max(one,abs(v[i]-z[i]));
  }
  z.swap(x);x.swap(y);
 }
 for(int t=0;t<T;t++){
  step(y,z,x,dg);
  x.swap(z);z.swap(y);
 }
 for(int i=0;i<N;i++)ret=max({ret,abs(x[i]-x0[i]),abs(z[i]-z0[i])});
 cout<<"stats "<<mode<<" "<<dg<<" "<<T<<" "<<E0<<" "<<ed<<" "<<flux<<" "<<peak<<" "<<one<<" "<<ret<<" "<<nmax<<" "<<backs<<" "<<residual<<"\n";
 if(mode<=1)for(int i=0;i<N;i++)cout<<time[i]<<" "<<first[i]<<" "<<strong[i]<<"\n";
}
int main(){
 cout<<setprecision(16);
 for(int x=0;x<10;x++)for(int y=0;y<10;y++)for(int z=0;z<5;z++)for(int w=0;w<9;w++)
 g[idx(x,y,z,w)]={idx(x+1,y,z,w),idx(x-1,y,z,w),idx(x,y+1,z+x,w),idx(x,y-1,z-x,w),idx(x,y,z,w+1),idx(x,y,z,w-1)};
 for(int m=0;m<4;m++)for(bool d:{false,true})trial(m,d,300);
}
