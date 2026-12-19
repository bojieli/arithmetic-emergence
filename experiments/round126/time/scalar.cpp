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
    r[i]=flux[i]+.001*ep*ep*E/(w*sqrt(w))-beta*(pow(s[i],5)-pow(bg,5));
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

int main(){
 int d,r,beta; double m,amp;
 while(scanf("%d %d %d %lf %lf",&d,&r,&beta,&m,&amp)==5){
  Model M(d,5); F mode(M.N);double norm=0;
  for(int i=0;i<M.N;i++){
   int x=i/5/M.W,z=i%5;double t=2*acos(-1.)/5;
   mode[i]=r?(x?cos(t):1)*cos(2*t*z):cos(t*x);norm+=mode[i]*mode[i];
  }
  F plus,minus;
  M.trajectory(mode,beta,m*d,amp/d,0,false,1000*d,&plus);
  M.trajectory(mode,beta,m*d,-amp/d,0,false,1000*d,&minus);
  for(int j=1;j<=250;j++)printf("%.17g ",(plus[j*d-1]-minus[j*d-1])/(2*norm));puts("");
 }
}
