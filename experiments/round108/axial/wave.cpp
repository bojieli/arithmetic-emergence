#include <cmath>
#include <array>
#include <vector>
#include <iostream>
#include <iomanip>
#include <complex>
#include <algorithm>
using namespace std;
using Z=complex<double>;
constexpr double K=.20890894205034952,A=84.79318771573914,B=35.209983648649875,C=12*(1+K),h=.2;
const double pi=acos(-1.),eta=1+.04*(-.8+.2*log(A));
struct Wave {Z a,b;};
int main(){
 cout<<setprecision(17);
 int n,id,num;
 double base,grad,gamma,ramp;
 while(cin>>id>>n>>base>>grad>>gamma>>ramp>>num){
  vector<Wave> u(n+10),v(n+10),tmp(n+10);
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
    double P=G*phi[i];
    avg[i]=-.8+.1*log(abs(V*V-P*P));
    mix[i]=.1*log(abs((V+P)/(V-P)));
    S[i]=G*(phi[i]-(K*(2*phi[i]-phi[i-1]-phi[i+1])+2*phi[i]-phi[i-5]-phi[i+5])/C);
   }
  };
  array<vector<double>,8> av,mi,se;
  for(int t=0;t<8;t++){calc(2000+t);av[t]=avg;mi[t]=mix;se[t]=S;}
  for(int t=0;t<=1000;t++){
    if(t%40==0){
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
    if(t==1000)break;
    if(t*h<ramp)calc(t);
    auto &a=t*h<ramp?avg:av[t%8],&b=t*h<ramp?mix:mi[t%8],&s=t*h<ramp?S:se[t%8];
    wrap(u);
    for(int i=5;i<n+5;i++)tmp[i]={s[i]*u[i].a,s[i]*u[i].b};
    wrap(tmp);
    double d=base+2*(K+1);
    for(int i=5;i<n+5;i++){
      auto L=[&](const vector<Wave>& z){
        return Wave{d*z[i].a-K*(z[i-1].a+z[i+1].a)-z[i-5].a-z[i+5].a,
          (C-d)*z[i].b+K*(z[i-1].b+z[i+1].b)+z[i-5].b+z[i+5].b};
      };
      Wave l=L(u),ls=L(tmp);
      v[i]={2.*u[i].a-v[i].a+.04*(a[i]*u[i].a+b[i]*u[i].b-l.a+gamma*(s[i]*l.a+ls.a)),
            2.*u[i].b-v[i].b+.04*(a[i]*u[i].b+b[i]*u[i].a-l.b+gamma*(s[i]*l.b+ls.b))};
    }
    swap(u,v);
  }
 }
}
