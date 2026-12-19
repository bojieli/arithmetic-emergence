#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <vector>
#include <algorithm>
using namespace std;
using Z=complex<double>;using V=vector<double>;
const double pi=acos(-1.);
int main(int argc,char**argv){
 int D=atoi(argv[1]); double L=atof(argv[2]),h=atof(argv[3]),R=atof(argv[4]),T=atof(argv[5]),rho=atof(argv[6]); string mode=argv[7];
 double g=mode.find("free")==string::npos?1:0,dt=rho*h;
 int n=lround(R/h),steps=lround(T/dt),stride=lround(8/dt);double p=.5*(D-1),factor=pow(L,3-D);
 V v(n+1),old(n+1),w(n+1),vol(n+1),lo(n+1),up(n+1),weight(n+1);vector<Z> u(n+1),inv(n+1),y(n+1),off(n+1);
 auto rr=[](double r,double w){return r*r+w*w*(1./12.-5./(8*pi*pi));};
 double s1=rr(78,96),s2=rr(210,156),a=1./3200,b=a;
 if(mode.find("lag")!=string::npos){b=1./4800;a=sqrt(((s1+s2)*a*a-s2*b*b)/s1);}
 if(mode.find("still")!=string::npos)a=b=0;
 if(mode.find("rev")!=string::npos)b=-b;
 bool wall=mode.find("wall")!=string::npos;
 Z step(0,.5*dt);
 double m1=0,m2=0;
 for(int j=0;j<=n;j++){
  double r=j*h,l=max(0.,r-.5*h),s=min(R,r+.5*h);
  vol[j]=factor*(pow(s,D)-pow(l,D))/D;
  weight[j]=factor*pow(s,D-1)/h;
  lo[j]=j?weight[j-1]/vol[j]:0;
  up[j]=j<n?weight[j]/vol[j]:0;
  if(j<n){
   inv[j]=1./(1.+step*(lo[j]+up[j])+(j?step*lo[j]*off[j-1]:0.));
   off[j]=-step*up[j]*inv[j];
  }
  auto shell=[&](double d,double W,double alpha){
   return polar(sqrt(4/(3*W*factor))*pow(r,-p)*pow(cos(pi*(r-d)/W),2),-.25*alpha*r*r);};
  if(abs(r-78)<48){u[j]=shell(78,96,a);m1+=norm(u[j])*vol[j];}
  if(abs(r-210)<78){u[j]=shell(210,156,b);m2+=norm(u[j])*vol[j];}
 }
 for(int j=0;j<=n;j++){
  u[j]/=sqrt(2*(j*h<130?m1:m2));
  old[j]=.5*dt*dt*g*norm(u[j]);
 }
 double out=0,prev=0;
 cout<<setprecision(16);
 for(int k=0;k<=steps;k++){
  double maxC=0;
  for(int j=0;j<n;j++){
   double sq=v[j]*v[j],nl=sq*sq;
   maxC=max(maxC,nl);
   w[j]=2*v[j]-old[j]+dt*dt*(up[j]*(v[j+1]-v[j])-(j?lo[j]*(v[j]-v[j-1]):0.)+g*norm(u[j])-v[j]*nl);
  }
  double qout=pow(1-h/R,p),fac=(rho-1)/(rho+1);
  w[n]=wall?2*v[n]-old[n]+dt*dt*(lo[n]*(v[n-1]-v[n])-pow(v[n],5)):qout*v[n-1]+fac*(qout*w[n-1]-v[n]);
  double flux=-(w[n]-old[n])/(2*dt)*(vol[n]*((w[n]+old[n]-2*v[n])/(dt*dt)+pow(v[n],5))+weight[n-1]*(v[n]-v[n-1]));
  if(k)out+=.5*dt*(flux+prev);prev=flux;
  if(k%stride==0){
   double A=0,K=0,P=0,H=0,B=0,F=0,G=0,m25=0,m50=0,m100=0,m2h=0,rad=0;
   for(int j=0;j<=n;j++){
    double r=j*h,s=v[j]*v[j],q=norm(u[j])*vol[j],vel=(w[j]-old[j])/(2*dt);
    auto frac=[&](double d){return q*(r<d?1:r==d?.5:0.);};
    A+=q;m25+=frac(25);m50+=frac(50);m100+=frac(100);m2h+=frac(2*h);
    K+=j?weight[j-1]*norm(u[j]-u[j-1]):0;
    H+=j?.5*weight[j-1]*pow(v[j]-v[j-1],2):0;
    P+=.5*vol[j]*vel*vel;B+=vol[j]*s*s*s/6;F-=g*q*v[j];rad+=r*r*q;
   }
   cout<<k*dt<<" "<<A<<" "<<m25<<" "<<m50<<" "<<m100<<" "<<m2h<<" "<<sqrt(rad)<<" "<<K+H+P+B+F<<" "<<out<<" "<<K<<" "<<H<<" "<<P<<" "<<B<<" "<<F<<" "<<norm(u[0])<<" "<<v[0]<<" "<<dt*dt*5*maxC<<"\n";
   if(!isfinite(A+K+H+P+B+F+out)||A>1.1||K>1e4)break;
  }
  if(k==steps)break;
  for(int j=0;j<n;j++){
   double arg=.5*g*dt*v[j];Z t=u[j]*Z(cos(arg),sin(arg));u[j]=t;
   y[j]=(t+(j?step*lo[j]*y[j-1]:0.))*inv[j];
  }
  for(int j=n-1;j>=0;j--){
   y[j]-=off[j]*y[j+1];double arg=.5*g*dt*w[j];
   u[j]=(2.*y[j]-u[j])*Z(cos(arg),sin(arg));
  }
  v.swap(old);v.swap(w);
 }
}
