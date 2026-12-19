#include "response.h"
#include <cmath>
#include <random>
#include <cstdio>
int main(){
 std::mt19937_64 rng(1625);
 std::uniform_real_distribution<double> u(-1.,1.);
 double worst=0,deriv=0;
 for(int i=0;i<100000;i++){
  double r=.5+100*std::abs(u(rng)),x=u(rng),j=u(rng),a=u(rng),b=u(rng),p=u(rng),q=u(rng),c=u(rng),d=u(rng);
  auto f=[&](double y,double z){return (1+y/r)*z*(2+z/r)/16;};
  double exact=f(j+p+q,x+a+b)-f(j+p,x+a)-f(j+q,x+b)+f(j,x);
  for(bool moving:{false,true}){
   double source=mixed_force(r,j,p,q,0,x,a,b,0,moving);
   worst=std::max(worst,std::abs(source-exact));
   double h=1e-5,y=moving?j+p+q:j,z=moving?x+a+b:x;
   double tangent=(f(y+h*d,z+h*c)-f(y-h*d,z-h*c))/(2*h);
   deriv=std::max(deriv,std::abs(mixed_force(r,j,p,q,d,x,a,b,c,moving)-source-tangent));
  }
 }
 printf("source %.12g tangent %.12g\n",worst,deriv);
 return !(worst<1e-12 && deriv<1e-8);
}
