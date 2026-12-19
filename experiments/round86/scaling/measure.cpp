// Prepend scan.cpp (up to main()) from round85/continuous before building.
#include <complex>
#include <vector>
using Z=std::complex<real>;
using std::vector;
struct Row{
 real s,P,r1,r2;
 vector<real> x;
};
Row shoot(int m,real s, real P){
 const real h=P/m;
 real u=0,v=4,y=1,p=0;
 vector<real> x;
 for(int i=0;i<m/2;i++){
  u+=v*h/2;y+=p*h/2;
  x.push_back(u);
  const real f=s+.2L*logl(fabsl(u))-(C+1);
  v+=h*f*u;p+=h*(C==15 ? f+15.2L : f+C+.2L)*y;
  u+=v*h/2;y+=p*h/2;
 }
 return {s,P,v,p,x};
}
Row solve(int m){
 real P=C==15?.808L:pi/sqrtl(C+.1L),s=C==15?.94L:.94L+.2L*logl(sqrtl(C+.1L)/4);
 for(int i=0;i<10;i++){
  Row r=shoot(m,s,P);
  if(fabsl(r.r1)+fabsl(r.r2)<2.e-13L)return r;
  real h=1e-5L;
  Row a=shoot(m,s+h,P),b=shoot(m,s,P+h);
  real A=(a.r1-r.r1)/h,B=(b.r1-r.r1)/h,C=(a.r2-r.r2)/h,D=(b.r2-r.r2)/h;
  s+=(B*r.r2-D*r.r1)/(A*D-B*C);
  P+=(C*r.r1-A*r.r2)/(A*D-B*C);
 }
 return shoot(m,s,P);
}
Mat quarter(const Row&r,real l){
 const real h=r.P/(2*r.x.size());
 real a=1,b=0,c=0,d=1;
 for(real x:r.x){
  real k=h*(r.s-.8L+.2L*logl(fabsl(x))-l);
  a+=h*c/2;b+=h*d/2;
  c+=k*a;d+=k*b;
  a+=h*c/2;b+=h*d/2;
 }
 return {a,b,c,d};
}
real coupling(const Row&r,real phi,real l){
 Mat f=quarter(r,C),g=quarter(r,l);
 const real m=2*r.x.size(), h=r.P/m;
 real omega=sinl(phi/2)/(2*g.a*g.b);
 real peak=r.x.back();
 Z u=peak,v(0,-peak*sinl(phi)/(2*f.a*f.b)),z=1,w(0,-omega),du=0,dv=0;
 for(int i=0;i<m;i++){
  real x=i<m/2?r.x[m/2-1-i]:-r.x[i-m/2];
  real k=h*(r.s-.8L+.2L*logl(fabsl(x)));
  u+=v*(h/2);z+=w*(h/2);du+=dv*(h/2);
  v+=(k-C*h)*u;w+=(k-l*h)*z;dv+=(k-l*h)*du+(.2L*h/x)*u*z;
  u+=v*(h/2);z+=w*(h/2);du+=dv*(h/2);
 }
 return std::abs(du+dv/Z(0,omega))/2;
}
int main(){
 real s0=root(0,1024,true);
 Flow lower=propagate(s0,0,1024),upper=propagate(s0,C,1024);
 real P=2*lower.D,b0=2*lower.m.b*lower.m.d,b1=2*upper.m.b*upper.m.d;
 real K=.2L*P*logl(2)*b1,d0=b0*2*lower.norm,d1=b1*2*upper.norm;
 real L=K/(4*d0),R=.2L*P*P*P*P*lower.slope()/(d0*sqrtl(K));
 printf("pred %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg\n",K,L,pi*sqrtl(101/L),-.2L*P*logl(2)*b0/(d0*lower.slope()),K/d1,R,b0,b1,d0,d1,P);
 for(int m:{4,8,16,32,64,128,256,512,1024,2048,4096}){
  if(C!=15&&m<512)continue;
  Row r=solve(m);
  Mat f=quarter(r,C);
  real alpha=2*asinl(sqrtl(f.a*f.d));
  real lo=C,hi=C+.15L;
  for(int i=0;i<44;i++){
    real mid=(lo+hi)/2;
    if(quarter(r,mid).a>0)lo=mid;else hi=mid;
  }
  real delta=((lo+hi)/2-C);
  real y=sinl(alpha/4);
  lo=0;hi=(C==15?.003L:.1L)/m;
  for(int i=0;i<44;i++){
   real mid=(lo+hi)/2;
   Mat q=quarter(r,mid);
   if(q.b*q.c>-y*y)lo=mid;else hi=mid;
  }
  real l=(lo+hi)/2;
  real g=coupling(r,alpha,l);
  printf("trial %d %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg %.17Lg\n",m,4*f.a*f.d,l,pi*sqrtl(101/l),r.s+.2L*logl(r.x.back())-s0,delta,g,exp(5.L*r.s)*r.x.back(),r.P,alpha,fabsl(r.r1)+fabsl(r.r2),fabsl(f.a*f.d-f.b*f.c-1));
 }
}
