#include <cmath>
#include <iostream>
#include <iomanip>
#include <array>
#include <algorithm>
using namespace std;
constexpr int m=5;
const double K=.20890894205034952,delta=2*acos(-1.)/5,eta=1+.04*(.2*log(84.79318771573914)-.8);
double e[4]={1,eta,eta,1};
const double invZ=(2/eta+1+1/(eta*eta))/4;
using A=array<double,10>;
struct State {A x,v;};
A add(A a,const A& b,double w){for(int i=0;i<10;i++)a[i]+=w*b[i];return a;}
A scale(A a,double z){for(auto&x:a)x*=z;return a;}
double mean(A x){double s=0;for(int i=0;i<m;i++)s+=x[i];return s/m;}
A filt(A x,double u){A y=x;for(int i=0;i<m;i++)y[i]-=u*K/(12*(1+K))*(2*x[i]-x[(i+1)%m]-x[(i+4)%m]);return y;}
struct Rule {
 A D{};
 double g;
 Rule(int q,int b,double gamma):g(gamma){for(int i=0;i<m;i++)D[i]=2*K*(1-cos(delta*(q*i+b)));}
 A force(A x,double u)const{
  A S=filt(x,u),F{},P{},R{},y{};
  for(int i=0;i<m;i++){double a=1/sqrt(1+S[i]*S[i]);F[i]=S[i]*a;P[i]=a*a*a;}
  for(int i=0;i<m;i++){
   double d=x[i+m],B=0,M=.5*D[i]*d*d;
   y[i+m]=D[i]*(2*g*F[i]-1)*d;
   for(int j:{(i+4)%m,(i+1)%m}){
    double ds=S[i]-S[j],dc=d-x[j+m];
    y[i]-=K*(x[i]-x[j]);y[i+m]+=K*(g*(F[i]+F[j])-1)*dc;
    B+=K*(F[i]+F[j])*ds;
    M+=.5*K*(ds*ds+.5*dc*dc);
   }
   R[i]=g*(B+P[i]*M)-u*pow(S[i],5);
  }
  return add(y,filt(R,u),1);
 }
 State deriv(State v)const{
  A y{};
  for(double t:e)y=add(y,force(scale(v.x,t),0),t*invZ/4);
  return {v.v,y};
 }
};
State step(State s,State v,double h){return {add(s.x,v.x,h),add(s.v,v.v,h)};}
double test(int q,int a,int b,int j,int n,double gamma){
 A x{};
 for(int i=0;i<m;i++){x[i]=.06*cos(delta*(a*i-j));x[m+i]=.2;}
 Rule r(q,b,gamma);
 if(n<0){
  State s{x,{}};
  double h=-6.4/n;
  for(int i=0;i< -n;i++){
   State k=r.deriv(s),l=r.deriv(step(s,k,h/2)),p=r.deriv(step(s,l,h/2)),t=r.deriv(step(s,p,h));
   s=step(step(step(step(s,k,h/6),l,h/3),p,h/3),t,h/6);
  }
  return mean(s.x);
 }
 A v{};
 double h=.2/n;
 for(int i=0;i<32*n;i++){
  double t=e[i%4],z=e[(i+1)%4];
  v=add(v,r.force(scale(x,t),1./n/n),t*h);
  x=add(x,v,h/(t*z));
 }
 return mean(x);
}
int main(){
 cout<<setprecision(17);
 for(int q:{2,1,-1})for(int a=1;a<5;a++)for(int b:{0,3})for(double g:{.032,0.})for(int n:{1,2,4,8,16,32,64,128,256,512,1024,-256,-512}){
  if(!g&&n!=256) continue;
  cout<<q<<' '<<a<<' '<<b<<' '<<g<<' '<<n;for(int j=0;j<m;j++)cout<<' '<<test(q,a,b,j,n,g);cout<<'\n';
 }
}
