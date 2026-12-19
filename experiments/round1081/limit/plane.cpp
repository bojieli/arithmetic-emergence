#include <cstdio>
#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
constexpr double c=.712768189823743,h=.04,dt=.02,r=c*c*dt*dt/(h*h);
inline double S(double u){
  if(u<=0)return 0;
  if(u>=1)return 1;
  return u*u*u*(10+u*(-15+6*u));
}
int d=120;
inline double F(double u,int T){
  if(T!=960)return S((u-225)/150);
  return S(.5+(u-240)/d)-2*S(.5+(u-450)/d)+S(.5+(u-660)/d);
}
inline double B(double t,double x,int T){return .004*(F(t-x,T)-F(t+x,T));}
inline double V(double u,double d){
 double s=min(1.,max(0.,.5+u/d));
 return (30/d)*s*s*(1-s)*(1-s);
}
int main(){
 int T=960; for(int D:{60,120,200}){ d=D;
 int m=ceil((T*c+178)/h)+4,n=2*m+1,center=m-2500;
 vector<double>a(n),b(n);
 for(int i=0;i<n;i++){
   double x=(i-center)*h/c,u=abs(x);
   a[i]=B(0,x,T);
   b[i]=-.004*copysign(1.,x)*(T==960 ? V(u-240,d)-2*V(u-450,d)+V(u-660,d):V(u-300,150));
 }
 b[0]=a[0];b[n-1]=a[n-1];
 double worst=0,sup=0,total=0,post=0,Ipost=0,half=0;
 for(int t=0;t<=T*50;t++){
    double err=0,late=0;
    for(int j=center-2500;j<=center+2500;j++){
      double x=(j-center)*h/c;
      err=max(err,abs(a[j]-B(t*dt,x,T)));
      if(abs(x)<.13*t*dt+.2)late=max(late,abs(a[j]));
    }
    worst=max(worst,err);
    total+=err*dt;
    if(t>=450*50)half+=err*dt;
    if(t>=880*50-1){
        post=max(post,late);
        Ipost+=late*dt;
    }
    for(int j=1;j+1<n;j++){
      double acc=r*(a[j-1]-2*a[j]+a[j+1]);
      b[j]=t>0?2*a[j]-b[j]+acc:a[j]+dt*b[j]+.5*acc;
    }
    for(double u:a)sup=max(sup,abs(u));
    a.swap(b);
 }
 printf("width %d peak %.12g, max error %.12g, integrated μtime %.10g t≥450 %.10g post supremum %.10g integrated μtime %.10g\n",d,sup,worst,total*1e6,half*1e6,post,Ipost*1e6);
 }
}
