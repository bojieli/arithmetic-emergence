#include <vector>
#include <array>
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <random>
using namespace std;
constexpr int N=32,G=125,L=N*G;
constexpr double h=.1,avg=.95;
using V=array<double,L>;
int X[G],Y[G],a[G],b[G];
struct Sys {
 V u{},v{},q{},px{},py{},f{},s{},z{};
 int mode;
 double low=10,meanerr=0;
 void field(){
  for(int i=0;i<L;i++)s[i]=(u[(i+G)%L]-u[i])/h;
  for(int l=0;l<L;l+=G){
   double mu=0,mq=0;
   for(int j=l;j<l+G;j++)mu+=s[j]*s[j];
   mu/=G;
   for(int j=l;j<l+G;j++){
    if(mode==1)q[j]=avg-.5*(s[j]*s[j]-mu);
    else if(mode==2)q[j]=avg;
    low=min(low,q[j]);mq+=q[j];z[j]=u[j]*(2+u[j]);
   }
   meanerr=max(meanerr,abs(mq/G-avg));
  }
  for(int l=0;l<L;l+=G)for(int k=0;k<G;k++){
   int i=l+k,r=(i+L-G)%L;
   double M=(4*z[i]-z[l+X[k]]-z[l+Y[k]]-z[l+a[k]]-z[l+b[k]])/8;
   f[i]=(q[i]*s[i]-q[r]*s[r])/h-(1+u[i])*M*.5;
  }
 }
 void kick(double dt,double om){
  for(int i=0;i<L;i++)v[i]+=dt*f[i];
  if(mode)return;
  double c=dt*om/sqrt(8.);
  for(int i=0;i<L;i++)z[i]=q[i]+s[i]*s[i]*.5;
  for(int l=0;l<L;l+=G)for(int k=0;k<G;k++){
   int i=l+k;px[i]-=c*(z[l+X[k]]-z[i]);py[i]-=c*(z[l+Y[k]]-z[i]);
  }
 }
 void drift(double dt,double om){
  for(int i=0;i<L;i++)u[i]+=dt*v[i];
  if(mode)return;
  double c=dt*om/sqrt(8.);
  for(int l=0;l<L;l+=G)for(int k=0;k<G;k++){
   int i=l+k;q[i]+=c*(px[l+a[k]]+py[l+b[k]]-px[i]-py[i]);
  }
 }
 double energy(){
  double E=0;
  for(int l=0;l<L;l+=G)for(int k=0;k<G;k++){
   int i=l+k;
   auto d=[&](int j){return (u[i]-u[j])*(2+u[i]+u[j]);};
   double x=d(l+X[k]),y=d(l+Y[k]);
   E+=(x*x+y*y)/64+.5*(v[i]*v[i]+q[i]*s[i]*s[i]+(q[i]-avg)*(q[i]-avg)+px[i]*px[i]+py[i]*py[i]);
  }
  return E;
 }
 double err(const Sys& B,double norm){
  double x=0;
  for(int i=0;i<L;i++){double du=u[i]-B.u[i],dv=v[i]-B.v[i];x+=du*du+dv*dv;}
  return sqrt(x/norm);
 }
};
int main(int argc,char** argv){
 for(int k=0;k<G;k++){
  int x=k/25,y=k/5%5,z=k%5;
  X[k]=((x+1)%5)*25+y*5+z;Y[k]=25*x+5*((y+1)%5)+(z+x)%5;
  a[X[k]]=k;b[Y[k]]=k;
 }
 double A=atof(argv[1]),r=atof(argv[2]);int seed=atoi(argv[3]),ref=atoi(argv[4]);
 mt19937 gen(seed);uniform_real_distribution<double> dist(-.06,.06);
 Sys F{},E{},C{};
 double norm=0;
 for(int l=0;l<L;l+=G){
  double mu=0;
  for(int k=0;k<G;k++){
   int i=l+k;
   F.u[i]=A*cos(2*M_PI*(l/G)/N)*cos(2*M_PI*(k/25)/5);
   norm+=F.u[i]*F.u[i];mu+=(F.q[i]=dist(gen));
  }
  for(int i=l;i<l+G;i++)F.q[i]+=avg-mu/G;
 }
 E=F;C=F;E.mode=1;C.mode=2;E.field();C.field();
 if(seed==0)F.q=E.q;
 F.field();
 double e0=F.energy(),ee=E.energy(),m=0,c=0,ec=0,dr=0,de=0,om=r/h;
 int n=ref*int(r);double dt=.01/n;
 for(int t=0;t<200;t++){
  for(Sys* p:{&F,&E,&C}){
   int steps=p->mode?ref*4:n;double d=.01/steps;
   p->kick(.5*d,om);
   for(int j=0;j<steps;j++){p->drift(d,om);p->field();p->kick(j==steps-1?.5*d:d,om);}
  }
  m=max(m,F.err(E,norm));c=max(c,F.err(C,norm));ec=max(ec,E.err(C,norm));
  dr=max(dr,abs(F.energy()/e0-1));de=max(de,abs(E.energy()/ee-1));
 }
 printf("%g %g %d %d %.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",A,r,seed,ref,m,c,ec,F.low,F.meanerr,dr,de);
 return F.low<.1||!isfinite(m);
}
