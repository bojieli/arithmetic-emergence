#include <cmath>
#include <complex>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Z=complex<double>;
int main(int argc,char** argv){
 double U=atof(argv[1]),A=.009208151015845567/atof(argv[2]),h=atof(argv[3]),dt=atof(argv[4]),W=atof(argv[6]);
 int mode=atoi(argv[5]),n=lround(1400/h)+1,K=lround(1/dt);
 double m2=(2-2*cos(2*M_PI/5))/8,r=(3+sqrt(5.))/2-U*sqrt(5.);
 vector<double> a(5*n),b(5*n),D(n);
 for(int i=1;i<n;i++){
  double x=i*h;D[i]=1/x;
  double amp=x*A*.5*exp(-.5*x*x/(W*W)),theta=atof(argv[7]);
  a[n+i]=amp*cos(theta);a[2*n+i]=amp*sin(theta);
  a[3*n+i]=amp*atof(argv[8]);
  b[4*n+i]=-sqrt(m2*r)*a[3*n+i];
  b[n+i]=sqrt(m2)*a[2*n+i];b[2*n+i]=-sqrt(m2)*a[n+i];
 }
 double J0=0,worst=0,bal=0,z0=0,alt=0;
 for(int t=0;t<=100*K;t++){
  double J=0,I=0,T=0,secondary=0;
  auto step=[&](int i){
   double B=1+a[i]*D[i];
   Z q=Z(a[n+i],a[2*n+i])*D[i],z=Z(a[3*n+i],a[4*n+i])*D[i];
   Z Q=conj(q),S=conj(z),q2=q*q;
   double d=1+r*.5;
   double f=2*B*(norm(q)+r*norm(z))+2*d*real(q2*S);
   Z g=B*B*q+2*d*B*Q*z+.5*r*norm(q)*q;
   Z j=r*B*B*z+d*B*q2;
   if(mode==1){
    Z L=2.*B*q+2.*Q*z+S*S,M=r*(2.*B*z+q2+2.*Q*S);
    f=real(Q*L+S*M);
    g=.5*(B*L+Q*M+z*conj(L)+S*conj(M));
    j=.5*(B*M+q*L+Q*conj(M)+S*conj(L));
   }
   if(mode==2){
    double e=r+.5;
    f+=2*e*real(z*z*q);
    g+=e*B*S*S;
    j+=2*e*B*Q*S;
   }
   double R=i*h;
   T+=dt*dt*m2*R*R*(-5*(r+.5)*B*imag(q*z*z)-2.5*r*imag(q*q*q*z)-2.5*imag(Q*z*z*z));
   double forces[5]={f,g.real(),g.imag(),j.real(),j.imag()};
   for(int k=0;k<5;k++){
    int l=k*n+i;
    double lap=(16*(a[l-1]+a[l+1])-30*a[l]-a[l+2]-(i==1?-a[l]:a[l-2]))/(12*h*h);
    double ac=lap-m2*forces[k]*i*h;
    b[l]=t?2*a[l]-b[l]+dt*dt*ac:a[l]+dt*(b[l]+.5*dt*ac);
   }
   double Jq=a[2*n+i]*b[n+i]-a[n+i]*b[2*n+i];
   double Jz=2*(a[4*n+i]*b[3*n+i]-a[3*n+i]*b[4*n+i]);
   J+=Jq+Jz;secondary+=Jz;if(i*h<=100)I+=Jq+Jz;
  };
  step(1);for(int i=2;i<n-2;i++)step(i);
  if(!t){J0=J;z0=secondary;}
  else bal+=T;
  worst=max(worst,abs(J/J0-1));
  double rec[]={t*dt,J/J0-1,(secondary-z0)/J0,bal/J0};fwrite(rec,8,4,stdout);
  a.swap(b);
 }
}
