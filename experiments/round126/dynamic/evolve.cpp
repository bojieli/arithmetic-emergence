#include <algorithm>
#include <cmath>
#include <complex>
#include <fstream>
#include <cstdio>
#include <cassert>
#include <vector>
using namespace std;
using Z=complex<double>;using Vec=vector<double>;
struct Profile{
 double N,mu,K,E;Vec r,a,b;
 bool read(istream& f){
  int n;if(!(f>>N>>n>>mu>>K>>E))return false;
  r.resize(n);a.resize(n);b.resize(n);for(int j=0;j<n;j++){f>>r[j]>>a[j]>>b[j];assert(f&&r[j]>0&&(j==0||r[j]>r[j-1]));}return true;
 }
 double get(double x,const Vec&v)const{
  int i=upper_bound(r.begin(),r.end(),x)-r.begin()-1;
  assert(i+2<(int)r.size());if(i<1)return v.front();
  double z=log(x/r[i])/.005;
  return v[i-1]*(-z*(z-1)*(z-2)/6)+v[i]*((z+1)*(z-1)*(z-2)/2)-v[i+1]*((z+1)*z*(z-2)/2)+v[i+2]*((z+1)*z*(z-1)/6);
 }
};
int id=0;
double fifth(double x){return x*x*x*x*x;}
void run(Profile &p,int c,int R,double h,double sigma,int mode,int bc){
 ++id;double tau=sigma*h/c,beta=pow(p.N,6),scale=mode==1?1.1:mode==2?.9:1,k=mode==4?0:1;
 int n=lround(R/h),T=lround((mode==4?160:960)/tau),period=lround(4/tau);
 Vec v(n+1),past(n+1),next(n+1),base(n+1),r(n+1),ir(n+1);
 vector<Z> u(n+1),mid(n+1),inv(n+1),upper(n+1);
 double M=0,B=0;
 Z off(0,-tau/(2*h*h)),diag=1.-2.*off;
 for(int j=1;j<=n;j++){
  r[j]=h*j;ir[j]=1/r[j];
  if(j<n){
   base[j]=r[j]*p.get(r[j],p.a);B+=base[j]*base[j]*h;
   u[j]=r[j]*p.get(r[j]/scale,p.a)*pow(scale,-1.5)*polar(1.,mode==3?.00375*r[j]*r[j]:0);M+=norm(u[j])*h;
   inv[j]=1./(diag-off*upper[j-1]);upper[j]=off*inv[j];
  }
  v[j]=(mode==5?1.05:1.)*r[j]*p.get(r[j],p.b);
 }
 for(int j=1;j<n;j++){u[j]/=sqrt(M);base[j]/=sqrt(B);}
 auto rhs=[&](int j){return h*h*(k*norm(u[j])*ir[j]-beta*r[j]*fifth(v[j]*ir[j]));};
 for(int j=1;j<=n;j++)past[j]=v[j]+.5*sigma*sigma*((j==n?v[j-1]:v[j+1])-2*v[j]+v[j-1]+rhs(j));
 double flux=0,oldflux=0;double phase=0;Z prev=1;
 for(int t=0;t<=T;t++){
  for(int j=1;j<n;j++)next[j]=2*v[j]-past[j]+sigma*sigma*(v[j+1]-2*v[j]+v[j-1]+rhs(j));
  next[n]=bc==0?v[n-1]+(sigma-1)/(sigma+1)*(next[n-1]-v[n]):2*v[n]-past[n]+sigma*sigma*(2*(v[n-1]-v[n])+rhs(n));
  double vr=(v[n]-v[n-1]+.5*((next[n]-2*v[n]+past[n])/(sigma*sigma)-rhs(n)))/h;
  double out=-vr*(next[n]-past[n])/(2*tau);
  if(t)flux+=.5*tau*(oldflux+out);
  oldflux=out;
  if(t%period==0){
   double mass=0,G=0,K=0,P=0,F=0,V=0,ms=0,core=0;
   Z overlap=0;
   for(int j=1;j<=n;j++){
    double d=norm(u[j]),w=j==n?.5:1.,vel=(next[j]-past[j])/(2*tau*c),phi=v[j]*ir[j];
    mass+=d*h;core+=d*h*(r[j]<25?1:r[j]==25?.5:0);
    ms+=r[j]*r[j]*d*h;overlap+=u[j]*base[j]*h;
    K+=norm(u[j]-u[j-1])/h;G+=.5*pow(v[j]-v[j-1],2)/h;
    P+=w*h*beta*pow(phi,6)*r[j]*r[j]/6;F+=.5*w*h*vel*vel;V+=k*d*phi*h;
   }
   phase+=arg(overlap*conj(prev));prev=overlap;
   assert(isfinite(mass+flux+phase+K+G+P+F+V));printf("%d %.2g %d %d %.3g %.3g %d %d %.8g %.15g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g\n",id,p.N,c,R,h,sigma,mode,bc,t*tau,mass,K+G+P+F-V,flux,K,G,P,F,V,sqrt(ms/mass),core,norm(overlap),phase,norm(u[1])/(h*h),p.mu,p.E);
  }
  if(t==T)break;
  for(int j=1;j<n;j++){
   u[j]*=polar(1.,.5*k*tau*v[j]*ir[j]);
   mid[j]=(u[j]-off*mid[j-1])*inv[j];
  }
  for(int j=n-1;j>=1;j--){
   mid[j]-=upper[j]*mid[j+1];
   u[j]=(2.*mid[j]-u[j])*polar(1.,.5*k*tau*next[j]*ir[j]);
  }
  v.swap(past);v.swap(next);
 }
 fflush(stdout);
}
int main(){
 ifstream f("profiles.txt");Profile p;
 puts("id N c R h sigma mode bc t mass energy flux K G P F V rms core fidelity phase center mu Eref");
 while(p.read(f)){
  for(int c:{1,4})for(int m=0;m<=4;m++)run(p,c,160,.2,.8,m,0);
  for(int m:{0,1,3}){
   run(p,1,320,.2,.8,m,0);run(p,1,160,.2,.8,m,1);run(p,1,160,.1,.8,m,0);
   if(p.N==1&&m!=3){run(p,1,160,.05,.8,m,0);run(p,1,160,.2,.4,m,0);run(p,1,640,.2,.8,m,0);}
  }
  for(int c:{1,4}){run(p,c,160,.2,.8,5,0);run(p,c,640,.2,.8,3,0);}
 }
 assert(id==52);
}
