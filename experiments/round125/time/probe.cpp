#include <cstdio>
#include <array>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
const double K=.20890894205034952,C=12*(1+K),tau=.04;
const double a0=.2*log(84.79318771573914)-.8,eta=1+tau*a0,a1=(1/eta-1)/tau;
using F=vector<double>;
struct Model{
 int W,N;
 double ep,k,H;
 vector<array<int,12>> adj;
 F mean,s,v,b,r,flux;
 Model(int d,int size=0):W(size?size:100*d),N(25*W),ep(1./d),k(K*ep*ep),H(1+K-k),adj(N),mean(N),s(N),v(N),b(N),r(N),flux(N){
  for(int i=0;i<N;i++){
   int x=i/5/W,w=i/5%W,z=i%5,j=0;
   for(int h:{1,-1,5,-5}){
    adj[i][j++]=idx(x+h,w,z);adj[i][j++]=idx(x,w,z+h*x);adj[i][j++]=idx(x,w+h,z);
   }
  }
 }
 int idx(int x,int w,int z){return ((x+5)%5*W+(w+W)%W)*5+(z+25)%5;}
 void avg(const F&u,F&y){
  for(int i=0;i<N;i+=5){
   double a=0;
   for(int j=i;j<i+5;j++)a+=u[j];
   for(int j=i;j<i+5;j++)y[j]=a/5;
  }
 }
 double lap(const F&u,int i){
  double p=0,q=0;
  for(int j=0;j<6;j++){p+=u[i]-u[adj[i][j]];q+=u[i]-u[adj[i][6+j]];}
  return k*p+H*q;
 }
 double trajectory(const F&mode,double beta,double phi,double ampl,int start,bool fixed,int steps=4, F* signal=nullptr){
  F old(N),u(N);
  for(int i=0;i<N;i++)(start?old:u)[i]=ampl*mode[i];
  if(signal)old=u;
  for(int n=0;n<steps;n++){
   bool lo=n%4==0||n%4==3;
   double bg=ep*phi*(fixed?1:2*(lo?1:eta)/(1+eta)),a=lo?a0:a1;
   avg(u,mean);
   for(int i=0;i<N;i++){
    double f=lap(mean,i)/C;s[i]=bg+mean[i]-f;v[i]=bg+u[i]-f;
    b[i]=s[i]/sqrt(ep*ep+s[i]*s[i]);
   }
   for(int i=0;i<N;i++){
    double J=0,E=0;
    for(int j=0;j<12;j++){
     int m=adj[i][j];
     double dw=v[i]-v[m],c=j<6?k:H;
     J+=c*(b[i]+b[m])*dw;
     E+=.5*c*dw*dw;
    }
    double w=ep*ep+s[i]*s[i];
    // Input-independent hold cancels the homogeneous background residual.
    flux[i]=.001*J;
    r[i]=flux[i]+.001*ep*ep*E/(w*sqrt(w))-beta*(s[i]*s[i]*s[i]-bg*bg*bg);
   }
   avg(r,mean);avg(flux,b);
   for(int i=0;i<N;i++)old[i]=2*u[i]-old[i]+tau*(a*u[i]-lap(u,i)+flux[i]-b[i]+mean[i]-lap(mean,i)/C);
   old.swap(u);
   if(signal&&(n+1)%4==0){
    double val=0,peak=0;
    for(int i=0;i<N;i++){val+=u[i]*mode[i];peak=max(peak,abs(u[i])+abs(bg));}
    if(peak>=.5)abort();
    signal->push_back(val);
   }
  }
  double inner=0,norm=0,ci=0,cn=0;
  for(int i=0;i<N;i++){double y=mode[i]*(start?old:u)[i]-ci,x=inner+y;ci=(x-inner)-y;inner=x; y=mode[i]*mode[i]-cn;x=norm+y;cn=(x-norm)-y;norm=x;}
  return inner/norm;
 }
};
#ifndef CLOCKRUN
int main(){
 double eigen[4][5];for(auto&v:eigen)for(auto&x:v)if(scanf("%lf",&x)!=1)return 1;
 for(int d:{1,8}){
  Model m(d);
  for(int r=-1;r<=2;r++)for(int j:{0,1,2}){
   F mode(m.N);
   for(int i=0;i<m.N;i++)mode[i]=eigen[r+1][i/5/m.W]*cos(2*acos(-1.)*(j*double(i/5%m.W)/m.W+max(r,0)*double(i%5)/5));
   for(bool fixed:{false,true})for(double beta:{0.,1.})for(double phi:{-.01,0.,.01}){
    auto tr=[&](double amp){
     double sum=0;
     for(int basis:{0,1})for(int sign:{1,-1})sum+=sign*m.trajectory(mode,beta,phi,sign*amp,basis,fixed);
     return sum/(2*amp);
    };
    double coarse=tr(1e-4/d),fine=tr(5e-5/d);
    printf("%d %d %d %d %.0f %.2f %.17g %.17g %.17g\n",d,r,j,int(fixed),beta,phi,coarse,fine,(4*fine-coarse)/3);
   }
  }
 }
}

#endif
