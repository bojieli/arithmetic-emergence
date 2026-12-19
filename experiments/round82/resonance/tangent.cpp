#include <cmath>
#include <cstdio>
int main(){
 double eps,l,z,y;
 int m;
 const double h=.19671567867310397;
 while(scanf("%lf%lf%lf%lf%d",&eps,&l,&z,&y,&m)==5){
  double u=84.7944954564049*(1+eps), v=u, a=z,b=1,c=y,d=0;
  for(int i=0;i<8*m;i++){
   double g=.2*log(fabs(u));
   double f=2+h*h*(g-.8-l);
   double r=f*a-b,s=f*c-d,w=2*u-v+h*h*u*(g-16);
   b=a;a=r;d=c;c=s;v=u;u=w;
  }
  printf("%.16g\n",asinh(hypot(a-z*b+y*d,c-z*d-y*b)/(2*fabs(y))));
 }
}
