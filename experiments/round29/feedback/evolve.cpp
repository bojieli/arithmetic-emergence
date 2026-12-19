// Spherical one-winding sector. Angles, internal circumference and 4 pi
// are divided out of all extensive quantities.
#include <vector>
#include <complex>
#include <cmath>
#include <algorithm>
#include <iostream>
#include <iomanip>
#include <cstdlib>
#include <cassert>
using namespace std;
using Z=complex<double>;
constexpr double L=12, alpha=.1, pi=3.141592653589793;
double sq(double x){return x*x;}
struct Cell { Z f,p; double a=0,b=0,w=0,g=0,Phi=0,flux=0; };
int main(int argc,char** argv){
  assert(argc==9);
  int r=atoi(argv[1]);
  double e=atof(argv[2]),m=atof(argv[3]),h=atof(argv[4]),dt=atof(argv[5]),T=atof(argv[6]),R=atof(argv[7]);
  double k=2*pi*r/L,w=sqrt(1+3*alpha+k*k),M=m*m;
  int N=lround(R/h),steps=lround(T/dt);
  vector<Cell> c(N+1);
  for(int j=0;j<N;j++){
    auto &z=c[j];
    z.f=exp(-alpha*sq((j+.5)*h)/2); z.p=Z(0,w)*z.f;
    z.w=(sq(j+.5)+1./12)*h*h*h;
    z.g=sq(j+1)*h; // area / step
  }
  double Q=0,E=0,G=0,maxG=0;
  auto gauss=[&](){
    Q=0;
    for(int j=0;j<N;j++){
      auto &z=c[j];
      Q+=z.w*imag(conj(z.f)*z.p);
      z.flux=e*Q;
    }
    double potential=e*Q/((N+.5)*h);
    for(int j=N-1;j>=0;j--){
      auto &z=c[j];
      potential+=z.flux/z.g;
      z.Phi=potential;
    }
  };
  double angle=0;
  auto freeflow=[&](double t){
    Z old=c[0].f;
    for(int j=0;j<N;j++){
      auto &z=c[j]; z.f+=t*z.p; z.a+=t*z.b;
    }
    angle+=arg(conj(old)*c[0].f);
  };
  auto kick=[&](double t){
    // Potential kick preserves angular momentum at each cell,
    // so the previously computed Coulomb potential is unchanged.
    for(int j=0;j<N;j++){
      auto &z=c[j],&n=c[j+1],&l=c[max(0,j-1)];
      double g0=j?l.g:0,d=k-e*z.a,u=norm(z.f);
      Z lap=(z.g*(n.f-z.f)+g0*(l.f-z.f))/z.w;
      double al=(z.g*(n.a-z.a)+g0*(l.a-z.a))/z.w;
      z.p+=t*(lap-(1+sq(d)-alpha*log(max(1e-300,u)))*z.f);
      z.b+=t*(al+e*d*u-(e?M*sin(e*L*z.a)/(e*L):M*z.a));
    }
    for(int j=0;j<N;j++){
      auto &z=c[j]; Z phase=polar(1.,e*t*z.Phi);
      z.f*=phase; z.p*=phase;
    }
  };
  double E0=0,Q0=0,dE=0,dQ=0,maxAngle=0,minSignal=1,minAmp=1,maxAmp=1,maxA=0,maxField=0,shift=0,field=0,scalar=0;
  int mistaken=0,samples=0, corrected_mistakes=0, wrapped_mistakes=0;
  vector<double> lifts(N),prevAngle(N);
  double maxStep=0, maxAdjusted=0;
  auto observe=[&](int it){
    gauss();
    double U=sq(e*Q)/((N+.5)*h),S=0,H=0,norm0=0;
    Z visibility=0,corrected=0,wrapped=0;
    for(int j=0;j<N;j++){
      auto &z=c[j],&n=c[j+1];
      double u=norm(z.f),d=k-e*z.a;
      H+=z.w*(norm(z.p)+(1+sq(d)+alpha-alpha*log(max(u,1e-300)))*u)+z.g*norm(n.f-z.f);
      S+=z.w*(sq(z.b)+M*(e?sq(2*sin(e*L*z.a/2)/(e*L)):sq(z.a)))+z.g*sq(n.a-z.a);
      U+=sq(z.flux)/z.g;
      Z sample=polar(u*z.w,d*L/12);
      visibility+=sample;
      double principal=arg(polar(1.,e*L*z.a));
      maxStep=max(maxStep,abs(e*L*z.a-prevAngle[j]));
      prevAngle[j]=e*L*z.a;
      lifts[j]+=remainder(principal-lifts[j],2*pi);
      corrected+=sample*polar(1.,lifts[j]/12);
      wrapped+=sample*polar(1.,principal/12);
      norm0+=u*z.w;
      double q=e*z.w*imag(conj(z.f)*z.p);
      double flux=z.g*(z.Phi-(j==N-1?e*Q/((N+.5)*h):n.Phi));
      double prev=j?c[j-1].g*(c[j-1].Phi-z.Phi):0;
      maxG=max(maxG,abs(flux-prev-q)/(1+abs(e*Q)));
      maxA=max(maxA,abs(e*L*z.a));
    }
    E=(H+S+U)/2; field=(S+U)/2; scalar=S/2;
    if(it==0){E0=E;Q0=Q;}
    dE=max(dE,abs(E/E0-1)); dQ=max(dQ,abs(Q/Q0-1));
    maxField=max(maxField,field/E0);
    shift=arg(visibility*polar(1.,-k*L/12));
    maxAngle=max(maxAngle,abs(shift)); minSignal=min(minSignal,abs(visibility)/norm0);
    minAmp=min(minAmp,abs(c[0].f)); maxAmp=max(maxAmp,abs(c[0].f));
    mistaken+=abs(shift)>=pi/12; samples++;
    double adj=abs(arg(corrected*polar(1.,-k*L/12)));
    maxAdjusted=max(maxAdjusted,adj);
    corrected_mistakes+=adj>=pi/12;
    wrapped_mistakes+=abs(arg(wrapped*polar(1.,-k*L/12)))>=pi/12;
  };
  observe(0);
  for(int i=1;i<=steps;i++){
    freeflow(dt/2); gauss(); kick(dt); freeflow(dt/2);
    if(i%lround(atof(argv[8])/dt)==0||i==steps) observe(i);
  }
  cout<<setprecision(15)<<E0<<" "<<dE<<" "<<dQ<<" "<<maxG<<" "<<angle-w*T<<" "<<maxAngle<<" "<<minSignal<<" "<<minAmp<<" "<<maxAmp<<" "<<maxA<<" "<<maxField<<" "<<scalar/E0<<" "<<shift<<" "<<mistaken<<" "<<samples<<" "<<c[0].a<<" "<<maxStep<<" "<<maxAdjusted<<" "<<corrected_mistakes<<" "<<wrapped_mistakes<<"\n";
}
