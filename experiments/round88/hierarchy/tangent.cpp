#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
int main(){
 double eps,l,z,y;
 int m,order;
 const double h=.19671567867310397;
 while(scanf("%lf%lf%lf%lf%d%d",&eps,&l,&z,&y,&m,&order)==6){
  double u=84.7944954564049*(1+eps), v=u, a=z,b=1,c=y,d=0;
  double t=1,p=1,peak=1,disp=0;
  for(int i=0;i<8*m;i++){
   double A=copysign(fabs(u)>60.?84.7944954564049:35.207678554106884,u);
   double e=u-A;
   disp=max(disp,fabs(e));
   double g=.2*log(fabs(u));
   double f=2+h*h*(g-.8-l-.2*e/A+(order>=3?.1*e*e/(A*A):0.)-(order>=4?e*e*e/(15*A*A*A):0.));
   double r=f*a-b,s=f*c-d,w=2*u-v+h*h*(u*(g-16)-.1*e*e/A+(order>=3?e*e*e/(30*A*A):0.)-(order>=4?e*e*e*e/(60*A*A*A):0.));
   double tt=f*t-p;
   peak=max(peak,fabs(tt));p=t;t=tt;
   b=a;a=r;d=c;c=s;v=u;u=w;
  }
  printf("%.16g %.16g %.16g\n",asinh(hypot(a-z*b+y*d,c-z*d-y*b)/(2*fabs(y))),peak,disp);
 }
}
