#include <cstdio>
#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
constexpr double c=.712768189823743,h=.04,dt=.02,r=c*c*dt*dt/(h*h);
inline double F(double u){
  double w=1;
  if(u<180||u>720)return 0;
  if(u>600)u-=600,w=3;
  else if(u>390)u-=390,w=2;
  else u-=180;
  u=min(1.,u/120);
  double f=u*u*u*(10+u*(-15+6*u));
  return w==1?f:(w==2?1-2*f:f-1);
}
inline double B(double t,double x){return .004*(F(t-x)-F(t+x));}
inline double V(double u){
 double s=min(1.,max(0.,.5+u/120));
 return .25*s*s*(1-s)*(1-s);
}
int main(){
 int m=ceil((960*c+178)/h)+4,n=2*m+1,center=m-2500;
 vector<double>a(n),b(n);
 for(int i=0;i<n;i++){
   double x=(i-center)*h/c,u=abs(x);
   a[i]=B(0,x);
   b[i]=-.004*copysign(1.,x)*(V(u-240)-2*V(u-450)+V(u-660));
 }
 double worst=0,sup=0,total=0;
 for(int t=0;t<=48000;t++){
    if(true){
      double err=0;
      for(int j=center-2200;j<=center+2200;j++)err=max(err,abs(a[j]-B(t*dt,(j-center)*h/c)));
      worst=max(worst,err);
      total+=err*dt;
    }
    for(int j=1;j+1<n;j++){
      double acc=r*(a[j-1]-2*a[j]+a[j+1]);
      b[j]=t>0?2*a[j]-b[j]+acc:a[j]+dt*b[j]+.5*acc;
    }
    if(true)for(double u:a)sup=max(sup,abs(u));
    a.swap(b);
 }
 printf("n %d, peak field %.12g, inner max %.12g, integral upper sampled microtime %.10g\n",n,sup,worst,total*1e6);
}
