#include <algorithm>
#include <array>
#include <complex>
#include <iomanip>
#include <cmath>
#include <iostream>
using V=std::complex<double>;
const double T=2*std::acos(-1.),delta=T/5;
double F(double u){
    return u==0?0:.004*u*std::log(std::max(1.e-100,u*u));
}
int main(){
 std::cout<<std::setprecision(17);
 int L,a,b,q,mask;
 double alpha,beta,origin,rplus,rminus;
 while(std::cin>>L>>a>>b>>q>>mask>>alpha>>beta>>origin>>rplus>>rminus){
  int s=1;
  while((2*s)%5!=b)s++;
  double h=.25*std::pow(.04,s);
  std::array<int,3> cols={a,20,35},m={4,34,-26},j={1,13,-11};
  std::array<double,3> shift={0,rplus,rminus};
  std::array<V,3>Z{};
  for(int w=0;w<L;++w){
   double t=T*(origin+w)/(5*L),v=0;
   for(int c=0;c<3;++c)if(mask&(1<<c)){
     for(int z=0;z<5;z++){
       double p=h*std::cos(m[c]*t+delta*(z-q*s*cols[c])+alpha+shift[c]);
       double r=h*std::cos(3*t+2*delta*(z+q*s*cols[c])+beta);
       v+=(F(p+r)-F(p)-F(r))/5;
     }
   }
   for(int k=0;k<3;k++)Z[k]+=v*std::polar(2./L,-T*j[k]*w/L);
  }
  for(auto z:Z)std::cout<<z.real()<<" "<<z.imag()<<" ";
  std::cout<<"\n";
 }
}
