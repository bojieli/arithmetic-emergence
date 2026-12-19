#include <cmath>
#include <complex>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Z=complex<double>;
int main(int argc,char** argv){
 double U=atof(argv[1]),A=.009208151015845567/atof(argv[2]),h=atof(argv[3]),dt=atof(argv[4]),W=atof(argv[6]);
 int mode=atoi(argv[5]),n=lround(9600/h)+1,K=lround(1/dt);
 double m2=(2-2*cos(2*M_PI/5))/8,r=(3+sqrt(5.))/2-U*sqrt(5.);
 vector<double> a(5*n),b(5*n),D(n);
 double ext=atof(argv[7]),s=atof(argv[8]);
 auto f=[&](double x){return ext*.5*erfc((2200-x)/(s*sqrt(2.)));};
 auto F=[&](double x){double t=(x-2200)/s;return (x-2200)*f(x)+ext*s*exp(-.5*t*t)/sqrt(2*M_PI);};
 for(int i=1;i<n;i++){
  double x=i*h;D[i]=1/x;a[i]=.5*(F(x)-F(-x));b[i]=.5*(f(x)-f(-x));
  a[n+i]=x*A*.5*exp(-.5*x*x/(W*W));b[2*n+i]=-sqrt(m2)*a[n+i];
 }
 for(int t=0;t<=8010*K;t++){
  if(t%(K/10)==0){
   int i=lround(10/h);
   double v[5];for(int k=0;k<5;k++)v[k]=a[k*n+i]/10;
   fwrite(v,8,5,stdout);
  }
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
   double forces[5]={f,g.real(),g.imag(),j.real(),j.imag()};
   for(int k=0;k<5;k++){
    int l=k*n+i;
    double lap=(16*(a[l-1]+a[l+1])-30*a[l]-a[l+2]-(i==1?-a[l]:a[l-2]))/(12*h*h);
    double ac=lap-m2*forces[k]*i*h;
    b[l]=t?2*a[l]-b[l]+dt*dt*ac:a[l]+dt*(b[l]+.5*dt*ac);
   }
  };
  step(1);for(int i=2;i<n-2;i++)step(i);
  a.swap(b);
 }
}
