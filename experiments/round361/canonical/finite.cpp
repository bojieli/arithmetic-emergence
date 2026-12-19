#include <array>
#include <cmath>
#include <complex>
#include <vector>
#include <algorithm>
#include <iostream>
#include <iomanip>
using namespace std;
using Z=complex<double>;
constexpr int M=200,L=5*M;
struct V{double q,p;};
using State=array<V,L>;
array<array<int,4>,L> adj;
double a,b;
bool freegraph;
double F(double q){
 if(a==0)return q;
 const double t[]={.06943184420297371,.33000947820757187,.6699905217924281,.9305681557970262};
 const double w[]={.17392742256872692,.32607257743127305,.32607257743127305,.17392742256872692};
 double s=0;for(int i=0;i<4;i++)s+=w[i]*exp(-a*tanh(q*t[i]));
 return q*s;
}
double rhs(const State &s,State &D){
 array<double,L> f,g,T,U;
 double E=0;
 for(int i=0;i<L;i++){
  T[i]=tanh(s[i].q);f[i]=exp(-a*T[i]);g[i]=exp(b*T[i]);
  U[i]=freegraph?F(s[i].q):s[i].q;
 }
 for(int i=0;i<L;i++){
  auto [q,p]=s[i];double v=p/(f[i]*f[i]);
  E+=.5*p*v;
  double force=-a*(1-T[i]*T[i])*p*v;
  for(int j:adj[i]){
    double diff=U[i]-U[j],B=freegraph?1:g[i]*g[j];
    E+=.25*B*diff*diff;
    force-=freegraph?f[i]*diff:B*diff*(1+.5*b*(1-T[i]*T[i])*diff);
  }
  D[i]={v,force};
 }
 return E;
}
void add(const State &s,State &x,const State &D,double dt){
 for(int i=0;i<L;i++)x[i]={s[i].q+dt*D[i].q,s[i].p+dt*D[i].p};
}
void step(State &s,double dt){
 State u,v,w,z,x;
 rhs(s,u);add(s,x,u,dt*.5);
 rhs(x,v);add(s,x,v,dt*.5);
 rhs(x,w);add(s,x,w,dt);
 rhs(x,z);
 for(int i=0;i<L;i++){
  s[i].q+=dt*(u[i].q+2*v[i].q+2*w[i].q+z[i].q)/6;
  s[i].p+=dt*(u[i].p+2*v[i].p+2*w[i].p+z[i].p)/6;
 }
}
int main(){
 int r;double p,k,l,m,ov;
 cout<<setprecision(17);
 for(int x=0;x<M;x++)for(int z=0;z<5;z++)adj[x*5+z]={((x+1)%M)*5+z,((x+M-1)%M)*5+z,x*5+(z+x)%5,x*5+(z+M-x)%5};
 while(cin>>r>>p>>k>>l>>m>>ov){
  Z A[5],B[5];
  for(int j=0;j<5;j++){double s,t,u,v;cin>>s>>t>>u>>v;A[j]={s,t};B[j]={u,v};}
  double pi=acos(-1.),om=2*sin(k/2),T=4*pi/om;
  auto plain=[&](double x){return Z(cos(x),sin(x));};
  for(int trial=0;trial<5;trial++){
   a=trial==1?0:trial==2?-1:1;b=trial==1?1:trial>=3?-1:0;freegraph=trial==4;
   for(int j=0;j<4;j++){
    double h=1e-4/(1<<min(j,2));int count=ceil(T/.05)*(j==3?2:1);double dt=T/count;
    Z obs=0;double de=0,peak=0;
    for(int sign:{-1,1}){
     State s,f;
     for(int i=0;i<L;i++){
      int x=i/5,z=i%5;
      Z y=plain(2*pi*r*z/5+p*x)*h*double(sign);
      Z U=A[x%5]*y,V=B[x%5]*y*plain(-k*x);
      double Q=2*real(U+V),P=2*imag(l*U+m*V),q=Q;
      for(int k=0;k<4;k++)q+=(Q-F(q))*exp(a*tanh(q));
      s[i]={q,P*exp(-a*tanh(q))};
     }
     double E0=rhs(s,f);
     for(int n=0;n<count;n++){
      step(s,dt);
      if(n%20==0||n+1==count){
       de=max(de,abs(rhs(s,f)/E0-1));
       for(auto [q,p]:s)peak=max(peak,abs(q));
      }
     }
     for(int i=0;i<L;i++){
      double q=s[i].q,P=s[i].p*exp(a*tanh(q));
      obs+=plain(-k*(i/5)+om*T)*Z(P,-om*F(q))/(2*L*T*h*h);
     }
    }
    double d=om-l+m;
    Z target=-(a+b)*(l*l+m*m+om*om)*ov*(abs(d)<1e-12?Z(1.):(plain(d*T)-1.)/Z(0,d*T));
    cout<<r<<" "<<trial<<" "<<h<<" "<<dt<<" "<<real(obs)<<" "<<imag(obs)<<" "<<real(target)<<" "<<imag(target)<<" "<<abs(obs-target)<<" "<<de<<" "<<peak<<endl;
   }
  }
 }
}
