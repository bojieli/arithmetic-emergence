// Continuous-time validation independent of pump.cpp. Complex spinor
// Schrödinger RK4, central numerical derivative of H for the current.
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
using Z=std::complex<double>;
const double tau=2*std::acos(-1.), dk=1.e-5;
struct H {double r;Z v;};
struct State {Z a,b;double Q;};
struct Inputs {double a,b,c,d,o,w,T; int n,steps;};
H ham(Inputs p,double k,double t){
  double x=p.a*k+p.b*tau*t/p.T, y=p.c*k+p.d*tau*t/p.T;
  double u=x+p.w*std::sin(y), v=y+p.w*std::sin(x);
  double delta=0.6*(std::cos(v)+p.o);
  return {1.2*std::sin(v),1.+delta+(1.-delta)*std::polar(1.,-u)};
}
State derivative(Inputs p,double k,double t,State s){
  H m=ham(p,k,t),l=ham(p,k-dk,t),r=ham(p,k+dk,t);
  Z mi(0,-1);
  double J=((r.r-l.r)*(norm(s.a)-norm(s.b))+2*real(conj(s.a)*s.b*(r.v-l.v)))/(2*dk);
  return {mi*(m.r*s.a+m.v*s.b),mi*(conj(m.v)*s.a-m.r*s.b),J};
}
State shift(State x,State y,double f){return {x.a+y.a*f,x.b+y.b*f,x.Q+y.Q*f};}
int main(){
  Inputs p;
  while(std::cin>>p.a>>p.b>>p.c>>p.d>>p.o>>p.w>>p.T>>p.n>>p.steps){
    double q=0,drift=0;
    for(int i=0;i<p.n;i++){
      double k=tau*i/p.n,dt=p.T/p.steps;
      H m=ham(p,k,0);double E=sqrt(m.r*m.r+norm(m.v));
      Z a=-m.v,b=E+m.r; if(m.r<0){a=E-m.r;b=-conj(m.v);}
      double L=sqrt(norm(a)+norm(b));
      State s{a/L,b/L,0};
      for(int j=0;j<p.steps;j++){
        double t=j*dt;
        State f=derivative(p,k,t,s),g=derivative(p,k,t+dt/2,shift(s,f,dt/2));
        State h=derivative(p,k,t+dt/2,shift(s,g,dt/2)),r=derivative(p,k,t+dt,shift(s,h,dt));
        s=shift(shift(shift(shift(s,f,dt/6),g,dt/3),h,dt/3),r,dt/6);
      }
      drift=std::max(drift,std::abs(norm(s.a)+norm(s.b)-1));
      q+=s.Q;
    }
    std::cout<<std::setprecision(14)<<q/p.n<<" "<<drift<<std::endl;
  }
}
