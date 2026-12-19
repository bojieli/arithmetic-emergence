#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
#include <complex>
#include <algorithm>
using namespace std;
using Z=complex<double>;
constexpr double K0=.20890894205034952,A=84.79318771573914,B=35.209983648649875,C=12*(1+K0);
const double pi=acos(-1.),eta=1+.04*(-.8+.2*log(A));
int main(){
 cout<<setprecision(17);
 int n,id,num,m;
 double base,grad,gamma;
 while(cin>>id>>n>>base>>grad>>gamma>>num>>m){
  double h=.2/m,K=K0/(m*m),J=1+K0-K;
  vector<Z> u(n+10),v(n+10);
  for(int k=0;k<num;k++){
   double q,w,r,s;cin>>q>>w>>r>>s;
   for(int i=0;i<n;i++){
    Z y=polar(w,q*(i-n/2));
    u[i+5]+=y;v[i+5]+=y*Z(r,s);
   }
  }
  auto wrap=[&](auto& f){for(int i=0;i<5;i++){ f[i]=f[n+i];f[n+i+5]=f[i+5];}};
  vector<double> x(n+10),phi(n+10),S(n+10),T(n+10);
  for(int i=5;i<n+5;i++){
     x[i]=(i-5-n/2)*h;
     phi[i]=grad*x[i]*min(1.,(n*h/2-abs(x[i]))/30.);
  }
  wrap(phi);
  for(int i=5;i<n+5;i++)T[i]=phi[i]-(K*(2*phi[i]-phi[i-1]-phi[i+1])+J*(2*phi[i]-phi[i-5]-phi[i+5]))/C;
  double peak=0,prior=0,phase=0,minamp=1e10,maxstep=0;
  for(int t=0;t<=600*m;t++){
    if(t%4==0){
      double Q=0,X=0,Y=0,M=0,far=0;
      for(int i=5;i<n+5;i++){
       double q=imag(conj(u[i])*v[i]),y=norm(u[i]);
       Q+=q;X+=q*x[i];M+=y;Y+=y*x[i];
       if(abs(x[i])>n*h/2-32)far+=y;
      }
      double z=X/Q/h+n/2+5;
      int j=floor(z);
      Z a=0;
      for(int k=-1;k<=2;k++){
          double w=1;
          for(int r=-1;r<=2;r++)if(k!=r)w*=(z-j-r)/(k-r);
          a+=w*u[j+k];
      }
      double p=-arg(a),step=remainder(p-prior,2*pi);
      if(t){phase+=step;maxstep=max(maxstep,abs(step));}
      prior=p;minamp=min(minamp,abs(a));
      if(t==600*m){for(int i=5;i<n+5;i++)peak=max(peak,abs(phi[i]/m)*2/(1+eta)+sqrt(norm(u[i])));}
      if(t%(40*m)==0)cout<<id<<" "<<t*h<<" "<<Q<<" "<<X/Q<<" "<<Y/M<<" "<<phase<<" "<<minamp<<" "<<maxstep<<" "<<far/M<<" "<<peak<<"\n";
    }
    if(t==600*m)break;
    double level=t*h<24?.5-.5*cos(pi*t*h/24):1.;
    double G=level*2*((t%4==0||t%4==3)?1.:eta)/(1+eta);
    double a=-.8+.2*log(t%4==0||t%4==3?A:B);
    for(int i=5;i<n+5;i++){
      double y=G*T[i];
      S[i]=y/sqrt(1+y*y);
    }
    wrap(S);wrap(u);
    for(int i=5;i<n+5;i++){
      double l=K*(1-gamma*(S[i]+S[i-1])),r=K*(1-gamma*(S[i]+S[i+1]));
      double L=J*(1-gamma*(S[i]+S[i-5])),R=J*(1-gamma*(S[i]+S[i+5]));
      Z f=l*u[i-1]+r*u[i+1]+L*u[i-5]+R*u[i+5];
      v[i]=2.*u[i]-v[i]+.04*((a-base*(1-2*gamma*S[i])-l-r-L-R)*u[i]+f);
      peak=max(peak,abs(G*phi[i]/m)+sqrt(norm(u[i])));
    }
    swap(u,v);
  }
 }
}
