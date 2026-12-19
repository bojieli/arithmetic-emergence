#include <cmath>
#include <complex>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
using C=complex<double>;
constexpr double tau=6.28318530717958647693;
int main(int argc,char**argv){
 if(argc!=10)return 1;
 double m=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]),T=atof(argv[4]),width=atof(argv[5]),L=atof(argv[6]),a=atof(argv[7]),cycles=atof(argv[8]);
 FILE *out=fopen(argv[9],"w");
 int M=ceil(9*L/(tau*width)),N=2*M+1,steps=lround(T/dt);
 vector<C> f(N),p(N);vector<double> k(N),old(N);
 auto w2=[&](double u){double s=sin(h*u*.5);return m*m+4*s*s*(1+s*s/3)/(h*h);};
 for(int i=0;i<N;i++){k[i]=(i-M)*tau/L; f[i]=exp(-.5*pow(width*k[i],2)); p[i]=C(0,-sqrt(w2(k[i])))*f[i];}
 // Common carrier exp(i*A*x) times finite Fourier sum. On an impulse A changes and both sums
 // acquire exp(-i*dA*X), kept as a scalar phase bookkeeping term.
 double x=0.,A=0.,phase=0.,jump=0.,workphase=0.,q0=0.,f0=0.;
 C last=0.;
 fprintf(out,"t x phase shift amp charge width energy A maxJump\n");
 for(int j=0;j<=steps;j++){
  double Q=0.,E=0.,r2=0.; C mid=0.;
  for(int i=0;i<N;i++){
   Q-=imag(conj(f[i])*p[i]);
   E+=.5*(norm(p[i])+w2(k[i]+A)*norm(f[i]));
   if(i)mid-= (conj(f[i])*p[i-1]-conj(p[i])*f[i-1])/C(0.,2.);
  }
  // First circular moment of real charge density
  double X=arg(mid)*L/tau;
  C field=0.,vel=0.;
  for(int i=0;i<N;i++){C z=polar(1.,k[i]*X);field+=f[i]*z;vel+=p[i]*z;}
  if(j==0){q0=Q;f0=abs(field);}
  if(j){
   double d=arg(field*conj(last))+A*(X-x);
   jump=max(jump,abs(d));phase-=d;
  }
  // Circular rms width (same as linear rms for a narrow packet)
  r2=2*(1-abs(mid)/Q)*pow(L/tau,2);
  fprintf(out,"%.6f %.12g %.13g %.13g %.12g %.14g %.12g %.12g %.12g %.12g\n",j*dt,X,phase,workphase,abs(field)/f0,Q/q0,sqrt(max(0.,r2)),E/q0,A,jump);
  if(j==steps)break;
  double B=m*a*pow(sin(tau*cycles*(j+.5)*dt/T),3);
  workphase+=(B-A)*X; A=B;
  x=X;last=field;
  for(int i=0;i<N;i++){
   double w=sqrt(w2(k[i]+A)),c=cos(w*dt),s=sin(w*dt);
   C g=f[i]*c+p[i]*s/w;p[i]=p[i]*c-f[i]*s*w;f[i]=g;
  }
 }
 fclose(out);
}
