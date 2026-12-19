// Two charged species, spherical spatial symmetry, one internal harmonic each.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
using C=complex<double>;
constexpr double pi=3.141592653589793,L=12,e=.2,T=32,R=48;
double sq(double x){return x*x;}
struct Cell { C f[2],p[2]; double a=0,b=0,w=0,g=0,U=0,flux=0; };
int main(){
  int n[2],r[2],branch;
  double h,dt,m,amp[2]={1,0},seed,phase;
  cout<<setprecision(17);
  while(cin>>n[0]>>n[1]>>r[0]>>r[1]>>branch>>amp[1]>>m>>seed>>phase>>h>>dt){
    const int N=lround(R/h),steps=lround(T/dt);
    vector<Cell> c(N+1);
    const double bg=2*pi*branch/(L*e);
    double alpha[]={.1,.14},mass2[]={1.,1.35},q[2],k[2],omega[2];
    for(int i:{0,1}){
      q[i]=e*n[i]; k[i]=2*pi*r[i]/L;
      omega[i]=sqrt(mass2[i]+3*alpha[i]-alpha[i]*log(max(1e-300,sq(amp[i])))+sq(k[i]-q[i]*bg));
    }
    for(int j=0;j<N;j++){
      auto &z=c[j];
      double x=(j+.5)*h;
      z.w=(sq(j+.5)+1./12)*h*h*h;
      z.g=sq(j+1)*h;
      z.a=seed*exp(-.05*x*x);
      for(int i:{0,1}){
        z.f[i]=polar(amp[i]*exp(-alpha[i]*x*x/2),i*phase);
        z.p[i]=C(0,omega[i])*z.f[i];
      }
    }
    double Q[2],flux;
    auto gauss=[&](){
      Q[0]=Q[1]=0;
      for(int j=0;j<N;j++){
        auto &z=c[j];
        for(int i:{0,1}) Q[i]+=z.w*imag(conj(z.f[i])*z.p[i]);
        z.flux=q[0]*Q[0]+q[1]*Q[1];
      }
      flux=c[N-1].flux;
      double potential=flux/((N+.5)*h);
      for(int j=N-1;j>=0;j--){
        auto &z=c[j];
        potential+=z.flux/z.g;
        z.U=potential;
      }
    };
    double angle=0;
    auto drift=[&](double t){
      C old=c[0].f[0];
      for(int j=0;j<N;j++){
        auto &z=c[j];
        for(int i:{0,1}) z.f[i]+=t*z.p[i];
        z.a+=t*z.b;
      }
      angle+=arg(conj(old)*c[0].f[0]);
    };
    auto kick=[&](){
      for(int j=0;j<N;j++){
        auto &z=c[j],&u=c[j+1],&l=c[max(0,j-1)];
        double g0=j?l.g:0;
        double al=(z.g*(u.a-z.a)+g0*(l.a-z.a))/z.w;
        double source=0;
        for(int i:{0,1}){
          double d=k[i]-q[i]*(bg+z.a),v=norm(z.f[i]);
          C lap=(z.g*(u.f[i]-z.f[i])+g0*(l.f[i]-z.f[i]))/z.w;
          z.p[i]+=dt*(lap-(mass2[i]+sq(d)-alpha[i]*log(max(1e-300,v)))*z.f[i]);
          source+=q[i]*d*v;
        }
        z.b+=dt*(al+source-m*m*sin(e*L*z.a)/(e*L));
      }
      for(int j=0;j<N;j++) for(int i:{0,1}){
        auto &z=c[j]; C rot=polar(1.,q[i]*dt*z.U);
        z.f[i]*=rot; z.p[i]*=rot;
      }
    };
    double E0,Q0[2],dE=0,dQ=0,maxG=0,minAmp[2]={1,1},maxWilson=0;
    auto observe=[&](int it){
      gauss();
      double E=sq(flux)/((N+.5)*h);
      for(int j=0;j<N;j++){
        auto &z=c[j],&u=c[j+1];
        E+=z.w*(sq(z.b)+sq(2*m*sin(e*L*z.a/2)/(e*L)))+z.g*sq(u.a-z.a)+sq(z.flux)/z.g;
        double density=0;
        for(int i:{0,1}){
          double v=norm(z.f[i]),d=k[i]-q[i]*(bg+z.a);
          E+=z.w*(norm(z.p[i])+(mass2[i]+sq(d)+alpha[i]*(1-log(max(v,1e-300))))*v)+z.g*norm(u.f[i]-z.f[i]);
          density+=q[i]*z.w*imag(conj(z.f[i])*z.p[i]);
        }
        double out=z.g*(z.U-(j==N-1?flux/((N+.5)*h):u.U));
        double in=j?c[j-1].g*(c[j-1].U-z.U):0;
        maxG=max(maxG,abs(out-in-density)/(1+abs(flux)));
        maxWilson=max(maxWilson,abs(e*L*z.a));
      }
      if(it==0){E0=E/2;for(int i:{0,1}) Q0[i]=Q[i];}
      dE=max(dE,abs(E/(2*E0)-1));
      for(int i:{0,1}){
        if(Q0[i]!=0) dQ=max(dQ,abs(Q[i]/Q0[i]-1));
        minAmp[i]=min(minAmp[i],abs(c[0].f[i]));
      }
    };
    observe(0);
    for(int it=1;it<=steps;it++){
      drift(dt/2);gauss();kick();drift(dt/2);
      if(it%lround(.2/dt)==0) observe(it);
    }
    cout<<E0<<" "<<dE<<" "<<dQ<<" "<<maxG<<" "<<angle-omega[0]*T<<" "<<maxWilson<<" "<<minAmp[0]<<" "<<minAmp[1]<<" "<<c[0].a<<" ";
    for(int x=0;x<12;x++) for(int s:{0,1}) for(int i:{0,1}){
      C v=c[lround(x/h)].f[i]*polar(1.,k[i]*s*L/12);
      cout<<real(v)<<" "<<imag(v)<<" ";
    }
    cout<<"\n";
  }
}
