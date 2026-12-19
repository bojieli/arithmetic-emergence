#include <cmath>
#include <array>
#include <vector>
#include <iostream>
#include <iomanip>
#include <complex>
#include <algorithm>
using namespace std;
using Z=complex<double>;
constexpr double K0=.20890894205034952,A=84.79318771573914,B=35.209983648649875,C=12*(1+K0);
const double pi=acos(-1.),eta=1+.04*(-.8+.2*log(A));
struct Wave {Z a,b;};
int main(){
 cout<<setprecision(17);
 int n,id,num,m,law;
 double base,grad,gamma,ramp;
 while(cin>>id>>n>>base>>grad>>gamma>>ramp>>num>>m>>law){
  double h=.2/m,K=K0/(m*m),J=1+K0-K;
  vector<Wave> u(n+10),v(n+10);
  for(int k=0;k<num;k++){
   double q,w,r,s;cin>>q>>w>>r>>s;
   for(int i=0;i<n;i++){
    Z y=polar(w,q*(i-n/2));
    u[i+5].a+=y;v[i+5].a+=y*Z(r,s);
   }
  }
  auto wrap=[&](auto& f){for(int i=0;i<5;i++){ f[i]=f[n+i];f[n+i+5]=f[i+5];}};
  vector<double> x(n+10),avg(n+10),mix(n+10),S(n+10);
  for(int i=5;i<n+5;i++)x[i]=(i-5-n/2)*h;
  // Suppress the remote seam. All central readings use the linear region.
  vector<double> phi(n+10);
  for(int i=5;i<n+5;i++)phi[i]=grad*x[i]*min(1.,(n*h/2-abs(x[i]))/30.);
  wrap(phi);
  auto calc=[&](int t){
   double U[]={A,B,-B,-A,-A,-B,B,A};
   double V=U[t%8];
   double level=t*h<ramp?.5-.5*cos(pi*t*h/ramp):1.;
   double G=level*2*((t%4==0||t%4==3)?1.:eta)/(1+eta);
   for(int i=5;i<n+5;i++){
    double P=G*phi[i]/m;
    avg[i]=-.8+.1*log(abs(V*V-P*P));
    mix[i]=.1*log(abs((V+P)/(V-P)));
    // S here stores T(Pu)/epsilon before saturation, the common scale cancels.
    S[i]=G*(phi[i]-(K*(2*phi[i]-phi[i-1]-phi[i+1])+J*(2*phi[i]-phi[i-5]-phi[i+5]))/C);
    if(law!=2)S[i]/=sqrt(1+S[i]*S[i]);
   }
   wrap(S);
  };
  array<vector<double>,8> av,mi,se;
  for(int t=0;t<8;t++){calc(2000+t);av[t]=avg;mi[t]=mix;se[t]=S;}
  for(int t=0;t<=600*m;t++){
    if(t%(40*m)==0){
      double Q=0,X=0,Y=0,M=0,H=0,far=0,off=0;
      for(int i=5;i<n+5;i++){
       double q=imag(conj(u[i].a)*v[i].a+conj(u[i].b)*v[i].b);
       double y=norm(u[i].a)+norm(u[i].b);
       Q+=q;X+=q*x[i];M+=y;Y+=y*x[i];H+=q*x[i]*x[i];
       off+=norm(u[i].b);
       if(abs(x[i])>n*h/2-32)far+=y;
      }
      cout<<id<<" "<<t*h<<" "<<Q<<" "<<X/Q<<" "<<Y/M<<" "<<sqrt(abs(H/Q-X*X/Q/Q))<<" "<<far/M<<" "<<off/M<<"\n";
    }
    if(t==600*m)break;
    if(t*h<ramp)calc(t);
    auto &a=t*h<ramp?avg:av[t%8],&b=t*h<ramp?mix:mi[t%8],&s=t*h<ramp?S:se[t%8];
    wrap(u);
    for(int i=5;i<n+5;i++){
      double l=K*(1-gamma*(s[i]+s[i-1])),r=K*(1-gamma*(s[i]+s[i+1]));
      double L=J*(1-gamma*(s[i]+s[i-5])),R=J*(1-gamma*(s[i]+s[i+5]));
      double diag=l+r+L+R;
      double k=1-2*gamma*s[i];
      // Compare with anticommutator, which omits the edge correction.
      if(law==1)diag=2*(K+J)*k;
      Z f=l*u[i-1].a+r*u[i+1].a+L*u[i-5].a+R*u[i+5].a;
      Z g=l*u[i-1].b+r*u[i+1].b+L*u[i-5].b+R*u[i+5].b;
      v[i]={2.*u[i].a-v[i].a+.04*((a[i]-base*k-diag)*u[i].a+b[i]*u[i].b+f),
            2.*u[i].b-v[i].b+.04*((a[i]-(8*(K+J)-base)*k-diag)*u[i].b+b[i]*u[i].a-g)};
    }
    swap(u,v);
  }
 }
}
