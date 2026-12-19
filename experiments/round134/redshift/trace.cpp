#include <iostream>
#include <vector>
#include <cmath>
#include <iomanip>
#include <algorithm>
using namespace std;
using V=vector<double>;
constexpr double M=.01,pi=3.141592653589793;
V primitive(const V&v,double h){
 int j=v.size(); V u(j);
 for(int i=2;i<j;i+=2){
  u[i]=u[i-2]+h*(v[i-2]+4*v[i-1]+v[i])/3;
  if(i>=4)u[i-1]=u[i-4]+3*h*(v[i-4]+3*v[i-3]+3*v[i-2]+v[i-1])/8;
 }
 u[1]=u[4]-3*h*(v[1]+3*v[2]+3*v[3]+v[4])/8;
 return u;
}
struct Shell{double A,lambda,b;};
struct State{
 double a,v,s,w;
 State add(State t,double k){return {a+k*t.a,v+k*t.v,s+k*t.s,w+k*t.w};}
 State rhs(double l){return {v,-l/(a*a),w,(2*l*s/a-1)/(a*a)};}
};
int main(){
 cout<<setprecision(16);
 for(int mode:{0,1,2,3})for(int L:{16,32,64})for(int n:{64,128,256,512,1024})for(int steps:{8,16,32,64}){
 if(steps!=64&&n!=1024)continue;
 if((mode==0||mode==3)&&L!=16)continue;
 bool iso=mode==3;
 double h=1./n,H=mode==1||mode==2?sqrt(2*M/pow(L*.5,3)):0;
 V p(10*n+1,1),mu(p.size()),u(p.size()),v(p.size()),m(p.size());
 if(iso){
   for(int j=0;j<=10*n;j++)m[j]=M*exp(-pow(h*j,2))/pow(pi,1.5);
   for(int it=0;it<9;it++){
    for(int j=0;j<=10*n;j++){v[j]=4*pi*h*j*m[j]/p[j];u[j]=v[j]*h*j;}
    mu=primitive(u,h);V tail=primitive(v,h);
    for(int j=0;j<=10*n;j++)p[j]=1+.5*((j?mu[j]/(h*j):0)+tail.back()-tail[j]);
   }
 }
 auto F=[](double r){return erf(r)-2*r*exp(-r*r)/sqrt(pi);};
 vector<Shell> grid;
 V As(2*n+1);
 for(int j=0;j<=2*n;j++){
   double r=h*j,l=H*H/2,b=0,A=1;
   if(mode==2){
    double rho=M*exp(-r*r)/(pow(pi,1.5)*F(.5*L));
    l=j?M*F(r)/(F(.5*L)*r*r*r):4*pi*rho/3;
    b=4*pi*rho-3*l;
    A=1/sqrt(1+r*r*(H*H-2*l));
   }
   if(iso){
    A=p[j]*p[j];double R=r*A,rho=m[j]/pow(p[j],6);
    l=j?(p[j]*mu[j]-mu[j]*mu[j]/(2*r))/(R*R*R):4*pi*rho/3;
    b=4*pi*rho-3*l;
   }
   grid.push_back({A,l,b});As[j]=A;
 }
 double minR=10,minA=10,maxErr=0;
 auto geom=[&](int i,double time){
   auto [A,l,b]=grid[i];State y={1,H,0,0};
   double dt=time/steps;
   for(int j=0;j<steps;j++){
     auto k1=y.rhs(l), k2=y.add(k1,.5*dt).rhs(l),k3=y.add(k2,.5*dt).rhs(l),k4=y.add(k3,dt).rhs(l);
     y=y.add(k1,dt/6).add(k2,dt/3).add(k3,dt/3).add(k4,dt/6);
   }
   minR=min(minR,y.a);minA=min(minA,y.a+b*y.s);
   maxErr=max(maxErr,abs(y.v*y.v-H*H-2*l*(1/y.a-1)));
   return pair<double,double>{A*(y.a+b*y.s),A*(y.v+b*y.w)};
 };
 auto trace=[&](double t){
   V out;double z=0;
   for(int dir:{1,-1}){
    for(int k=0;k<2*n;k+=2){
     int i=dir>0?k:2*n-k;
     auto a=geom(i,t),b=geom(i+dir,t+h*a.first),c=geom(i+dir,t+h*b.first),d=geom(i+2*dir,t+2*h*c.first);
     t+=h/3*(a.first+2*b.first+2*c.first+d.first);
     z+=h/3*(a.second+2*b.second+2*c.second+d.second);
    }
    out.push_back(t);out.push_back(expm1(z));
   }
   return out;
 };
 double dt=.001;
 auto t=trace(0),left=trace(-dt),right=trace(dt);
 for(int j=0;j<=2*n;j++)geom(j,t[2]);
 cout<<mode<<" "<<(H==0?0:L)<<" "<<n<<" "<<steps<<" "<<H<<" "<<primitive(As,h).back();
 for(double a:t)cout<<" "<<a;
 for(int j:{0,2})cout<<" "<<(right[j]-left[j])/(2*dt)-1;
 cout<<" "<<minR<<" "<<minA<<" "<<maxErr<<endl;
 }
}
