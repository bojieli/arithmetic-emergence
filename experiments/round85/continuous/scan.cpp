// Continuous time on the R72 graph. Three-node Gauss collocation on a regularized quarter.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <limits>
using real=long double;
const real pi=acosl(-1.L);
struct Mat{
 real a,b,c,d;
 Mat operator+(const Mat&r)const{return {a+r.a,b+r.b,c+r.c,d+r.d};}
 Mat operator*(real t)const{return {t*a,t*b,t*c,t*d};}
};
struct Flow {
 Mat m={1,0,0,1};
 real D=0, q2=0, norm=0, deriv=0, kinetic=0, mass=0;
 real slope()const{return 1+deriv/norm;}
 real halftrace()const{return 1+2*m.b*m.c;}
};
Flow propagate(real s, real lambda, int n){
 Flow f;
 const real w=sqrtl(15.L)/10;
 const real c[3]={.5L-w,.5L,.5L+w};
 const real b[3]={5.L/18,4.L/9,5.L/18};
 const real a[3][3]={{5.L/36,2.L/9-2*w/3,5.L/36-w/3},
         {5.L/36+5*w/12,2.L/9,5.L/36-5*w/12},
         {5.L/36+w/3,2.L/9+2*w/3,5.L/36}};
 for(int i=0;i<n;i++){
  real r[3],q[3],dt[3];
  for(int j=0;j<3;j++){
   real t=(i+c[j])/n;
   real t5=t*t*t*t*t, z=pi*t5*t/2;
   real x=sinl(z), h=cosl(z);
   real L=x>.7L ? log1pl(-h*h)/2 : logl(x);
   q[j]=s-.8L+.2L*L;
   r[j]=16.1L-s+.2L*x*x*L/(h*h);
   dt[j]=3*pi*t5/(n*sqrtl(r[j]));
  }
  Mat y[3]={f.m,f.m,f.m},k[3];
  for(int it=0;it<=10;it++){
   for(int j=0;j<3;j++){
    Mat x=y[j];
    k[j]=Mat{x.c,x.d,(q[j]-lambda)*x.a,(q[j]-lambda)*x.b}*dt[j];
   }
   if(it<10)for(int j=0;j<3;j++)
    y[j]=f.m+k[0]*a[j][0]+k[1]*a[j][1]+k[2]*a[j][2];
  }
  for(int j=0;j<3;j++){
   f.m=f.m+k[j]*b[j];
   real h=dt[j]*b[j],u=y[j].a,v=y[j].c;
   f.D+=h;
   f.q2+=h*q[j]*q[j];
   f.mass+=h*u;
   f.norm+=h*u*u;
   f.kinetic+=h*v*v;
   f.deriv+=.5L*h*((q[j]-lambda)*u*u-v*v)/r[j];
  }
 }
 return f;
}
real root(real x, int n, bool sroot){
 real r=sroot?.9388L:(x-.8L-.2L*logl(2.L));
 for(int j=0;j<8;j++){
  Flow f=propagate(sroot?r:x,sroot?x:r,n);
  real dr=f.m.c*f.m.a/f.norm;
  if(sroot)dr/=-f.slope();
  r+=dr;
  if(fabsl(dr)<2e-15L)return r;
 }
 std::abort();
}
int main(){
 const int ns[]={0,3660,3680,6000};
 for(int n:{128,256,512,1024}){
  auto ld=[](int N){if(N==0)return 0.L;real a=sinl(pi/N),b=sinl(5*pi/N);return a*a+4*b*b;};
  real s0=root(0,n,true);
  for(int N:ns){
   real l=ld(N),sc=root(l,n,true);
   printf("threshold %d %d %.17Lg %.17Lg %.17Lg\n",n,N,l,exp(5.L*sc),1e6L*expm1l(5*(sc-s0)));
  }
  for(int ppm:{-1000,-100,-3,0,3,100,1000}){
   real s=s0+.2L*log1pl(ppm*1e-6L);
   real p=root(s,n,false),dx=1e-5L;
   Flow f=propagate(s,p,n);
   const real P=2*f.D;
   real dp=(root(s+dx,n,false)-root(s-dx,n,false))/(2*dx);
   Flow g=propagate(s,15,n);
   printf("carrier %d %d %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg\n",
   n,ppm,exp(5.L*s),p,P,f.slope(),dp,f.kinetic/f.norm,f.m.c,f.mass*f.mass/f.norm/f.D,g.halftrace(),g.m.a);
   for(int N:ns){
    real l=ld(N);
    Flow z=propagate(s,l,n);
    auto [a,b,c,d]=z.m;
    real ht=z.halftrace();
    real growth=0, freq=0, bound=0;
    if(N||ppm){
     if(l<p)growth=acoshl(ht)/P;
     else{
      freq=acosl(ht)/P;
      real beta=sqrtl(fabsl(c*d/(a*b)));
      bound=(1+P*beta)*expl(P*P*(sqrtl(z.q2/z.D)+l));
     }
    }
    printf("mode %d %d %d %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg\n",n,ppm,N,ht,growth,freq,bound,a*d-b*c-1);
   }
  }
 }
}
