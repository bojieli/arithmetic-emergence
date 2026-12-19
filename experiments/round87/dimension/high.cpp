// Re-evaluate in a two-component binary expansion including low terms.
#include <cmath>
#include <cstdio>
#include <vector>
#include <iostream>
#include <iomanip>
#include <string>
struct DD {
 double h,l;
 DD(double x=0,double r=0):h(x),l(r){}
 static inline DD normalize(double a,double b){
  double s=a+b;return {s,b-(s-a)};
 }
 inline DD operator+(DD b)const{
  double s=h+b.h,v=s-h,t=(h-(s-v))+(b.h-v);
  return normalize(s,t+(l+b.l));
 }
 inline DD operator-(DD b)const{return operator+({-b.h,-b.l});}
 inline DD operator*(DD b)const{
  double p=h*b.h;return normalize(p,std::fma(h,b.h,-p)+(h*b.l+l*b.h));
 }
};
inline DD operator*(double a,DD b){return b*a;}
inline DD operator-(double a,DD b){return DD(a)-b;}
inline std::ostream& operator<<(std::ostream&o,DD x){
 char buf[128];snprintf(buf,sizeof(buf),"%a,%a",x.h,x.l);return o<<buf;
}
#define DD_RUN
#include "pulse.cpp"
