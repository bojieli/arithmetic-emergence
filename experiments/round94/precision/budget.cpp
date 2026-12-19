#include <array>
#include <complex>
#include <cstdio>
#include <cmath>
#include <algorithm>
using namespace std;
constexpr int N=10*50*2*5;
constexpr double tau=6.2831853071795864769, h=.19671567867310397, A=84.7944954564049, B=35.207678554106884;
using vec=array<double,N>;
int idx(int x,int y,int w,int z){return (((x+10)%10*50+(y+50)%50)*2+(w+6)%2)*5+(z+100)%5;}
void apply(const vec&u,vec&p,double c,const vec&sigma,const vec*v=nullptr,const vec*w=nullptr,double g=0){
 for(int x=0;x<10;x++)for(int y=0;y<50;y++)for(int t=0;t<2;t++)for(int z=0;z<5;z++){
  int i=idx(x,y,t,z);double s=u[i],d=0;
  for(int r:{-1,1}){
   d+=.25*(u[idx(x+r,y,t,z)]-s);
   d+=.25*(u[idx(x,y+r,t,z+r*x)]-s);
   d+=.25*(u[idx(x,y,t+r,z)]-s);
   d+=u[idx(x+5*r,y,t,z)]-s;
   d+=u[idx(x,y+5*r,t,z)]-s;
   d+=u[idx(x,y,t+5*r,z)]-s;
  }
  p[i]=2*s-p[i]+h*h*(d+c*s+(g?g*sigma[i]*(*v)[i]*(*w)[i]:0.));
 }
}
complex<double> obs(const vec&u){
 complex<double> s=0;
 for(int j=-5;j<5;j++){
  double v=0;
  for(int x=0;x<10;x++)for(int z=0;z<5;z++)v+=cos(tau*z/5)*u[idx(x,5*j,0,z)];
  s+=v*polar(1.,-tau*j/5);
 }
 return s/500.;
}
int main(){
 double orb[8]={A,B,-B,-A,-A,-B,B,A};
 for(int a=0;a<5;a++)for(int b=0;b<5;b++){
  vec v{},w{},p{},q{},s{},aa{},m{},o{},r{},l{};
  for(int x=0;x<10;x++)for(int y=0;y<50;y++)for(int t=0;t<2;t++)for(int z=0;z<5;z++){
   int i=idx(x,y,t,z);
   s[i]=(x+y+t)%2?-1:1;
   aa[i]=s[i]*cos(tau*(5*a*x+y)/25);
   w[i]=cos(tau*(z-b*y)/5);
  }
  for(int n=0;n<66;n++){
   if(n==2)v=aa;
   double U=orb[n%8],c=.2*log(fabs(U))-.8,g=.2/U;
   apply(m,r,c,s,&v,&w,fabs(U)==A?g:0.);
   apply(o,l,c,s,&v,&w,fabs(U)==B?g:0.);
   apply(v,p,c,s);apply(w,q,c,s);
   swap(m,r);swap(o,l);swap(v,p);swap(w,q);
   if(n<=41){double L=0,V=0,W=0;for(int j=0;j<N;j++){L=max(L,fabs(v[j]+w[j]));V=max(V,fabs(v[j]));W=max(W,fabs(w[j]));}printf("%d %d %d %.17g %.17g %.17g\n",a,b,n,L,V,W);}
  }
 }
}
