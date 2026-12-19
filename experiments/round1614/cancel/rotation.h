#include <array>
#include <algorithm>
#include <cmath>
#include <numeric>
#include <stdexcept>
struct Rotation {
 using Vec=std::array<double,125>;
 Vec freeV{},axis{};
 static double dot(const Vec& x,const Vec& y){return std::inner_product(x.begin(),x.end(),y.begin(),0.);}
 static void remove(Vec& x,const Vec& y){
  double a=dot(x,y)/dot(y,y);
  for(int j=0;j<125;j++)x[j]-=a*y[j];
 }
 Rotation(const double* d,const double* v){
  Vec q[2]{},D,V;
  std::copy_n(d,125,D.begin());std::copy_n(v,125,V.begin());
  for(int k=0;k<125;k+=5)for(int m=1;m<=2;m++)
   for(int i=0;i<5;i++)for(int j=0;j<5;j++)
    q[m-1][k+i]+=m*std::sin(2*M_PI*m*(i-j)/5)*d[k+j]/25;
  freeV=V;axis=D;
  for(auto& t:q){remove(freeV,t);remove(axis,t);}
  remove(axis,freeV);
  double a=std::sqrt(dot(freeV,freeV)/dot(axis,axis));
  for(double& x:axis)x*=a;
  if(!(dot(axis,D)>0 && std::abs(dot(axis,freeV))<1e-11 && std::abs(dot(axis,axis)-dot(freeV,freeV))<1e-11))throw std::runtime_error("rotation");
  for(auto& t:q)if(!(std::abs(dot(freeV,t))+std::abs(dot(axis,t))<1e-11))throw std::runtime_error("charge");
 }
 static double angle(double r,int c){
  if(!c)return 0;
  bool inner=r<9.;
  double t=std::clamp((inner?9.-r:r-11.)/9.,0.,1.);
  double theta=(M_PI/2)*t*t*t*(10+t*(-15+6*t));
  double sign=(c%2?1.:-1.);
  if(inner)return sign*theta;
  return sign*(c<=2?1.:-1.)*std::asin(std::sin(theta)/3.6);
 }
 double velocity(double v,double r,int c,int j)const{
  double t=angle(r,c);
  return t==0?v:v+(std::cos(t)-1)*freeV[j]+std::sin(t)*axis[j];
 }
};
