// Width and timestep extension of R1067 inequality/plane.cpp.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
constexpr double c=.712768189823743;
inline double S(double u){
 if(u<=0)return 0;
 if(u>=1)return 1;
 return u*u*u*(10+u*(-15+6*u));
}
inline double F(double x,double d){
 return S(.5+(x-240)/d)-2*S(.5+(x-450)/d)+S(.5+(x-660)/d);
}
inline double V(double u,double d){
 double s=min(1.,max(0.,.5+u/d));
 return (30/d)*s*s*(1-s)*(1-s);
}
int main(int argc,char**argv){
 double h=atof(argv[3]);int span=lround(100/h);double d=atof(argv[1]),dt=atof(argv[2]),r=c*c*dt*dt/(h*h);
 int rate=lround(1/dt),T=960,m=ceil((T*c+178)/h)+4,n=2*m+1,center=m-span;
 vector<double>a(n),b(n);
 auto B=[&](double t,double x){return .004*(F(t-x,d)-F(t+x,d));};
 for(int i=0;i<n;i++){
   double x=(i-center)*h/c,u=abs(x);
   a[i]=B(0,x);
   b[i]=-.004*copysign(1.,x)*(V(u-240,d)-2*V(u-450,d)+V(u-660,d));
 }
 b[0]=a[0];b[n-1]=a[n-1];
 double worst=0,total=0,post=0,Ipost=0,half=0;
 for(int t=0;t<=T*rate;t++){
    double err=0,late=0;
    for(int j=center-span;j<=center+span;j++){
      double x=(j-center)*h/c;
      err=max(err,abs(a[j]-B(t*dt,x)));
      if(abs(x)<.13*t*dt+.2)late=max(late,abs(a[j]));
    }
    worst=max(worst,err);total+=err*dt;
    if(t>=450*rate)half+=err*dt;
    if(t>=880*rate-1){post=max(post,late);Ipost+=late*dt;}
    for(int j=1;j+1<n;j++){
      double acc=r*(a[j-1]-2*a[j]+a[j+1]);
      b[j]=t>0?2*a[j]-b[j]+acc:a[j]+dt*b[j]+.5*acc;
    }
    a.swap(b);
 }
 printf("d %.0f dt %.2f max error %.12g integrated %.10g second %.10g post supremum %.10g post integrated %.10g\n",d,dt,worst,total*1e6,half*1e6,post,Ipost*1e6);
}
