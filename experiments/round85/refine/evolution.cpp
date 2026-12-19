#include <cmath>
#include <cstdio>
template <class R> void evolve(int m,double aa,double hh,double ppm,double l,double z,double y,long n){
 R h=hh,u=R(aa)*(1+R(ppm)*R(1e-6)),v=u,x=1,w=1;
 R a=z,b=1,c=y,d=0,peak=1;
 for(long i=0;i<n;i++){
  R g=R(.2)*std::log(std::abs(u));
  R f=R(2)+h*h*(g-R(.8)-R(l));
  R r=f*a-b,s=f*c-d,t=2*u-v+h*h*u*(g-16),p=2*x-w+h*h*x*(g-R(.8)-R(l));
  b=a;a=r;d=c;c=s;v=u;u=t;w=x;x=p;
  if(std::abs(x)>peak)peak=std::abs(x);
 }
 double q=std::asinh(std::hypot(double(a-z*b+y*d),double(c-z*d-y*b))/(2*std::abs(y)));
 printf("%.16g %.16g ",double(peak),q);
}
int main(){
 double A,h,e,l,z,y;
 int m;
 long n;
 while(scanf("%d%lf%lf%lf%lf%lf%lf%ld",&m,&A,&h,&e,&l,&z,&y,&n)==8){
  evolve<double>(m,A,h,e,l,z,y,n);
  evolve<long double>(m,A,h,e,l,z,y,n);
  printf("\n");fflush(stdout);
 }
}
