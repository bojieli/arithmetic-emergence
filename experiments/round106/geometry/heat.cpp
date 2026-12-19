#include <vector>
#include <array>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
const double pi=acos(-1.);
const double h=.19671567867310397,A=84.7944954564049,B=35.20767855410689;
int scale;
array<double,6> transverse(double t,bool compact){
 array<double,6> z{};
 if(compact){
  for(int i=0;i<10;i++){
   double k=pi*i/5;
   double w=exp(-t*(2.5-.5*cos(k)-2*cos(5*k)))/10;
   for(int j=0;j<=5;j++)z[j]+=w*cos(j*k);
  }
  return z;
 }
 int n=scale*(t>=160?96:512);
 double edge=t>=160?sqrt(56./(10*t)):pi;
#ifdef CHECK_RULE
 int nodes=t<=260?1536:int(15*sqrt(50.5*t+5*535)+1);
 n=t<=260?nodes:int(ceil(nodes/pi*sqrt(96./(10*t))));
 edge=pi*n/nodes;
#endif
 for(int i=0;i<n;i++){
  double k=edge*(i+.5)/n,c=cos(k);
  double w=exp(-t*(2.5-.5*c-2*cos(5*k)))*(edge/(n*pi));
  z[0]+=w;
  double a=1,b=c;
  for(int j=1;j<=5;j++){
   z[j]+=w*b;double u=2*c*b-a;a=b;b=u;
  }
 }
 return z;
}
double along(double t,double x){
 double alpha=asinh(x/(10*t))*.2;
 for(int i=0;i<4;i++)
  alpha-=(.5*sinh(alpha)+10*sinh(5*alpha)-x/t)/(.5*cosh(alpha)+50*cosh(5*alpha));
 double a=.5*t*cosh(alpha),b=2*t*cosh(5*alpha),p=.5*t*sinh(alpha),q=2*t*sinh(5*alpha);
 double expo=a+b-2.5*t-alpha*x;
 if(expo < -80)return 0;
 int n=scale*(t>=160?96:512);
 double edge=t>=160?sqrt(56./(10*t)):pi;
#ifdef CHECK_RULE
 int nodes=t<=260?1536:int(15*sqrt(50.5*t+5*535)+1);
 n=t<=260?nodes:int(ceil(nodes/pi*sqrt(96./(10*t))));
 edge=pi*n/nodes;
#endif
 double z=0;
 for(int i=0;i<n;i++){
  double k=edge*(i+.5)/n;
  z+=exp(a*(cos(k)-1)+b*(cos(5*k)-1))*cos(p*sin(k)+q*sin(5*k)-x*k);
 }
 return exp(expo)*z*(edge/(pi*n));
}
#ifndef TEMPERED
int main(int argc,char**argv){

 scale=atoi(argv[1]);double damp=atof(argv[2]);
 double y=exp(-damp);
 double a0=2+h*h*(.2*log(A)-.8),b0=2+h*h*(.2*log(B)-.8);
 double delta=(a0-b0)/2;
 double u=sqrt(2+delta*delta+sqrt(4+4*delta*delta+2*(cosh(damp)-1)));
 double mu=(u-(a0+b0)/2)/(h*h);
 double a=u+delta,b=u-delta;
 double pref=(a*b*b-a-b)/(2*y*(a+b)*(a*b-2));
 cerr<<"mu "<<setprecision(17)<<mu<<" pref "<<pref<<endl;
 cout<<setprecision(17);
 int d,compact;string name;
 while(cin>>name>>d>>compact){
  vector<double> w(d);for(auto &z:w)cin>>z;
  int n=264*scale;
  double dx=13.2/n;
  int nt=(d==2?6:(d==3?36:216));
  vector<double> acc(nt*11*3);
  for(int j=0;j<=n;j++){
   double t=exp(-4+j*dx);
   double sw=pref*dx*t*exp(-t*mu)*((j==0||j==n)?1:(j%2?4:2))/3.;
   vector<array<double,6>> vals;
   for(int k=1;k<d;k++)vals.push_back(transverse(w[k]*t,compact&&k==d-1));
   vector<double> tran(nt,sw);
   for(int idx=0;idx<nt;idx++){
    int code=idx;
    for(int k=0;k<d-1;k++,code/=6)tran[idx]*=vals[k][code%6];
   }
   for(int r=0;r<3;r++)for(int x=-5;x<=5;x++){
    double u=along(t*w[0],(120<<r)-x);
    for(int i=0;i<nt;i++)acc[(x+5)*3+33*i+r]+=tran[i]*u;
   }
  }
  for(int i=0;i<nt;i++)for(int x=-5;x<=5;x++){
   cout<<name<<" "<<i<<" "<<x;
   for(int r=0;r<3;r++)cout<<" "<<acc[(x+5)*3+33*i+r];
   cout<<'\n';
  }
  cout.flush();
 }
}
#endif
