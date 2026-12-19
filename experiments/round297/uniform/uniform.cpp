#include <cmath>
#include <iostream>
#include <iomanip>
#include <array>
#include <algorithm>
using namespace std;
constexpr int m=ORDER;
const double K=.20890894205034952,delta=2*acos(-1.)/m,eta=1+.04*(.2*log(84.79318771573914)-.8);
double e[4]={1,eta,eta,1};
const double invZ=(2/eta+1+1/(eta*eta))/4;
using A=array<double,2*m>;
struct State {A x,v;};
A add(A a,const A& b,double w){for(int i=0;i<2*m;i++)a[i]+=w*b[i];return a;}
A scale(A a,double z){for(auto&x:a)x*=z;return a;}
double mean(A x){double s=0;for(int i=0;i<m;i++)s+=x[i];return s/m;}
A filt(A x,double u){A y=x;for(int i=0;i<m;i++)y[i]-=u*K/(12*(1+K))*(2*x[i]-x[(i+1)%m]-x[(i+m-1)%m]);return y;}
struct Rule {
 A D{};
 double g;
 Rule(int q,int r,double gamma):g(gamma){for(int i=0;i<m;i++)D[i]=2*K*(1-cos(delta*((q*i*r)%m)));}
 A force(A x,double u)const{
  A S=filt(x,u),F{},P{},R{},y{};
  for(int i=0;i<m;i++){double a=1/sqrt(1+S[i]*S[i]);F[i]=S[i]*a;P[i]=a*a*a;}
  for(int i=0;i<m;i++){
   double d=x[i+m],B=0,M=.5*D[i]*d*d;
   y[i+m]=D[i]*(2*g*F[i]-1)*d;
   for(int j:{(i+m-1)%m,(i+1)%m}){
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
int main(){
 cout<<setprecision(17);
 for(double g:{.032,0.,.25,.5})for(int q=0;q<m;q++)for(int r=1;r<m;r++)for(int n:{-256,-512,1,256,1024}){
  if(m>11&&(q!=1||(n!=-512&&n!=1)))continue;
  if(g!=.032 && (q>1||n>0))continue;
  Rule rule(q,r,g);State s{};
  for(int i=m;i<2*m;i++)s.x[i]=.2;
  double h=.2/abs(n);
  for(int i=0;i<4*abs(n);i++){
   if(n<0){
    State k=rule.deriv(s),l=rule.deriv(step(s,k,h/2)),p=rule.deriv(step(s,l,h/2)),w=rule.deriv(step(s,p,h));
    s=step(step(step(step(s,k,h/6),l,h/3),p,h/3),w,h/6);
   }else{
    double t=e[i%4];
    s.v=add(s.v,rule.force(scale(s.x,t),1./n/n),t*h);
    s.x=add(s.x,s.v,h/(t*e[(i+1)%4]));
   }
   if((n==1 && i==3)|| (n>1||n<0)&&(i+1)%(abs(n)/2)==0)cout<<m<<' '<<q<<' '<<r<<' '<<g<<' '<<n<<' '<<2*(i+1)/abs(n)<<' '<<mean(s.x)<<'\n';
  }
 }
}
