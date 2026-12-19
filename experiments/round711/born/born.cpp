#include <cmath>
#include <cstdio>
#include <vector>
#include <cstdlib>
#include <algorithm>
using namespace std;
constexpr double m1=.17274575140626314,m2=.45225424859373686;
struct Field{
 int n;
 vector<double>a,b,l;
 Field(int n):n(n),a(n+4),b(n+4),l(n+4){}
 void lap(double h){
    a[0]=a[n];a[1]=a[n+1];a[n+2]=a[2];a[n+3]=a[3];
    for(int i=2;i<n+2;i++)l[i]=(16*(a[i-1]+a[i+1])-30*a[i]-a[i+2]-a[i-2])/(12*h*h);
 }
 void step(double c,int t,double dt){
    if(t) for(int i=2;i<n+2;i++) b[i]=2*a[i]-b[i]+dt*dt*c*l[i];
    else for(int i=2;i<n+2;i++)b[i]=a[i]+.5*dt*dt*c*l[i];
 }
 void done(){a.swap(b);}
};
double bump(double z){return abs(z)>=4?0:pow(1-z*z/16,6);}
#ifndef TRANSFER
int main(int argc,char**argv){
 int D=atoi(argv[1]);double h=atof(argv[2]),dt=h/4;
 int n=lround(4*D/h),end=lround((D+20)/dt),stride=lround(.1/dt),j=n*3/4+2;
 Field S(n),R(n),q(n),H(n),qs(n),Hs(n);
 for(int i=0;i<n;i++){S.a[i+2]=bump(i*h-2*D);R.a[i+2]=bump(i*h-3*D);}
 for(int t=0;t<=end;t++){
  if(t%stride==0)printf("%.1f %.14g %.14g %.14g %.14g %.14g\n",t*dt,H.a[j],q.a[j],R.a[j],Hs.a[j],S.a[j]);
  for(auto f:{&S,&R,&q,&H,&qs,&Hs})f->lap(h);
  for(int i=2;i<n+2;i++){
   S.l[i]=.49*S.l[i]-m1*S.a[i];
   R.l[i]=.49*R.l[i]-m2*R.a[i];
   q.l[i]-=.5*m1*S.a[i]*S.a[i];
   qs.l[i]=.49*qs.l[i]-.5*m1*S.a[i]*S.a[i];
   H.l[i]=.49*H.l[i]-m2*H.a[i]-2*m2*q.a[i]*R.a[i];
   Hs.l[i]=.49*Hs.l[i]-m2*Hs.a[i]-2*m2*qs.a[i]*R.a[i];
  }
  for(auto f:{&S,&R,&q,&H,&qs,&Hs}){f->step(1,t,dt);f->done();}
 }
}
#endif
