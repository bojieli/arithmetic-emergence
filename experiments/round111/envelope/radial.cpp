#include <cmath>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdio>
using namespace std;
struct Study{
 double K,a,b,q,beta,N;
 double smin,smax;int n;
 using V=vector<double>;
 const double pi=acos(-1.);
 struct Obs{
  double R,E,T,grad,quartic,mixed,drive,peak,asym,stat,err,curv,flux;
  void show() const{
   for(double x:{R,E,T,grad,quartic,mixed,drive,peak,asym,stat,err,curv,flux})printf("%.17g ",x);
  }
 };
 Obs solve(double R){
  // Piecewise linear gradient energy and trapezoidal onsite terms.
  const double scale=q*N/(2*pi*a),delta=2*beta*N/(pi*a);
  const double h=(smax-smin)/n;
  const double sc=b>0?log(sqrt(a/b)/(R*scale)):smax;
  const double gain=2*pi*a*scale*scale;
  V d(n+1),e(n+1),z(n+1),w(n+1),x(n+1),f(n+1),v(n+1);
  double err=1;
  for(int i=0;i<=n;i++){
   double s=smin+i*h;
   w[i]=exp(2*s-exp(2*s));
   x[i]=b>0?exp(2*(s-sc)):0;
   z[i]=log1p(exp(sc-max(s,0.)));
  }
  for(int k=0;k<35;k++){
   err=0;
   for(int i=0;i<=n;i++){
    double p=z[i],u=(i==0||i==n)?h*.5:h;
    double low=i?(p-z[i-1])/h:0;
    double high=i<n?(p-z[i+1])/h:p;
    double F=low+high+u*(x[i]*p*p*p+delta*w[i]*p-2*w[i]);
    double H=(i?1/h:0)+(i<n?1/h:1)+u*(3*x[i]*p*p+delta*w[i]);
    err=max(err,abs(F));
    d[i]=H-(i?1/(h*h*d[i-1]):0);
    f[i]=-F+(i?f[i-1]/(h*d[i-1]):0);
   }
   if(err<2e-11)break;
   for(int i=n;i>=0;i--){
    v[i]=(f[i]+(i<n?v[i+1]/h:0))/d[i];
    z[i]+=v[i];
   }
  }
  if(err>1.e-8)abort();
  double grad=.5*z[n]*z[n],quartic=0,mixed=0,drive=0,flux=z[n],curv=0;
  for(int i=0;i<=n;i++){
   double p=z[i],u=(i==0||i==n)?h*.5:h;
   if(i)grad+=.5*pow(p-z[i-1],2)/h;
   quartic+=.25*u*x[i]*pow(p,4);
   mixed+=.5*u*delta*w[i]*p*p;
   drive+=2*u*w[i]*p;
   flux+=u*(x[i]*p*p*p+delta*w[i]*p);
   e[i]=2*u*x[i]*p*p*p;
   f[i]=e[i]+(i?f[i-1]/(h*d[i-1]):0);
  }
  for(int i=n;i>=0;i--){
   v[i]=(f[i]+(i<n?v[i+1]/h:0))/d[i];
   curv+=e[i]*v[i];
  }
  double T=K*N/(R*R);
  return {R,T+gain*(grad+quartic+mixed-drive),T,gain*grad,gain*quartic,gain*mixed,gain*drive,
          z[0]*scale,z[n]*exp(smax-sc),2*(gain*quartic-T),err,4*T+gain*(4*quartic-curv),flux};
 }
 void run(){
  double lo=sqrt(K/N)*.01/q,hi=lo*1e6;
  if(b>0){
   if(solve(lo).stat>0||solve(hi).stat<0)abort();
   for(int j=0;j<39;j++){
    double R=sqrt(lo*hi);
    if(solve(R).stat>0)hi=R;else lo=R;
   }
  }
  double R=b>0?sqrt(lo*hi):sqrt(K/N)/q;
  const auto x=solve(R);
  x.show();
  for(double f:{.005,.002,.001}){
   double em=solve(R*exp(-f)).E,ep=solve(R*exp(f)).E;
   printf("%.17g ",(em+ep-2*x.E)/(f*f));
  }
  printf("\n");
 }
};
int main(){
 Study s;
 while(scanf("%lf%lf%lf%lf%lf%lf%lf%lf%d",&s.K,&s.a,&s.b,&s.q,&s.beta,&s.N,&s.smin,&s.smax,&s.n)==9)s.run();
}
