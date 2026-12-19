#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <array>
using namespace std;
constexpr double B=.95,A=.009208151015845567;
struct Jet{
 double a,b,c,d,y,z;
 Jet operator+(const Jet&o)const{return {a+o.a,b+o.b,c+o.c,d+o.d,y+o.y,z+o.z};}
 Jet operator-(const Jet&o)const{return {a-o.a,b-o.b,c-o.c,d-o.d,y-o.y,z-o.z};}
 Jet operator*(double h)const{return {a*h,b*h,c*h,d*h,y*h,z*h};}
 Jet operator*(const Jet&o)const{return {a*o.a,a*o.b+b*o.a,a*o.c+b*o.b+c*o.a,a*o.d+b*o.c+c*o.b+d*o.a,a*o.y+y*o.a,a*o.z+b*o.y+y*o.b+z*o.a};}
};
using Field=array<Jet,5>;
struct Phase{Field x,p;};
template<bool linear>
inline Phase rhs(const Phase&r){
 Phase out;
 Field Q,X;
 for(int j=0;j<5;j++){
  X[j]=r.x[j];X[j].a+=1.;
  Q[j]=r.x[j]*2.;
  if(!linear)Q[j]=Q[j]+r.x[j]*r.x[j];
 }
 for(int j=0;j<5;j++){
  auto q=(Q[(j+1)%5]+Q[(j+4)%5]-Q[j]*2.)*(1./16);
  if(!linear)q=q*X[j];
  q.y+=2*B*X[j].c;q.z+=6*B*X[j].d;
  out.x[j]=r.p[j];out.p[j]=q;
 }
 return out;
}
inline Phase plus_scaled(const Phase&r,const Phase&w,double h){
 Phase p;
 for(int j=0;j<5;j++){p.x[j]=r.x[j]+w.x[j]*h;p.p[j]=r.p[j]+w.p[j]*h;}
 return p;
}
template<bool linear>
Phase step(const Phase&r,double h){
 auto a=rhs<linear>(r),b=rhs<linear>(plus_scaled(r,a,h/2)),c=rhs<linear>(plus_scaled(r,b,h/2)),d=rhs<linear>(plus_scaled(r,c,h));
 auto e=plus_scaled(plus_scaled(r,a,h/6),d,h/6);
 return plus_scaled(plus_scaled(e,b,h/3),c,h/3);
}
template<bool linear>
void run(int K,double h,double scale,double W,double spacing){
 double G=sqrt(1.25),v=sqrt(B/5),m=sqrt((2-2*cos(2*M_PI*K/5))/8);
 int n=round(320/h);
 for(int i=0;i<n;i++){
  double s=G*(i-n/2)*h,T=-v*s/B,q=1/(W*W),r=s*q,F=A*scale*exp(-.5*s*r);
  Phase a;Jet f={F,-r*F,.5*(r*r-q)*F,(3*q-r*r)*r*F/6.,0.,0.};
  for(int j=0;j<5;j++){
   double t=2*M_PI*j*K/5.;
   a.x[j]=f*cos(t);a.p[j]=f*(m*sin(t));
  }
  int L=max(1,(int)ceil(abs(T)/spacing));
  double dt=T/L;
  for(int b=0;b<L;b++){
   auto u=step<linear>(a,dt),w=step<linear>(step<linear>(a,dt/2),dt/2);
   a=plus_scaled(w,plus_scaled(w,u,-1.),1./15);
  }
  for(int j=0;j<5;j++){
   auto x=a.x[j],p=a.p[j];
   double fields[4]={x.a,G*(p.a-v*x.b),x.a+x.y,G*(p.a+p.y-v*(x.b+x.z))};
   fwrite(fields,8,4,stdout);
  }
 }
}
int main(int argc,char**argv){
 int K=atoi(argv[1]);double h=atof(argv[2]),scale=atof(argv[3]),W=atof(argv[4]),dt=atof(argv[5]);
 if(atoi(argv[6]))run<true>(K,h,scale,W,dt);else run<false>(K,h,scale,W,dt);
}
