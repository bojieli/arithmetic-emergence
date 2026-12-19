#include <complex>
#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
using Z=complex<double>;
constexpr double K=.20890894205034952,C=12*(1+K);
int main(){
 int n;double q,pr,pi_,rr,ri,cr,ci;
 cout<<setprecision(17);
 while(cin>>n>>q>>pr>>pi_>>rr>>ri>>cr>>ci){
  vector<double>a(8*n),b(8*n);
  for(int i=0;i<8*n;i++){
   double x,y;cin>>x>>y;
   a[i]=-.8+.1*log(abs(x+y))+.1*log(abs(x-y));
   b[i]=.1*log(abs(x+y))-.1*log(abs(x-y));
  }
  Z e=polar(1.,q),h=polar(1.,5*q),f=polar(1.,-q),g=polar(1.,-5*q);
  vector<Z> u(n,1.),p(n,Z(pr,pi_)),v(n),r(n),phase(n);
  for(int i=0;i<n;i++){
   phase[i]=polar(1.,2*M_PI*i/n);v[i]=phase[i]*Z(cr,ci);r[i]=v[i]*Z(rr,ri);
  }
  auto lap=[&](const vector<Z>&x,int j){
   return K*(e*x[(j+1)%n]+f*x[(j+n-1)%n]-2.*x[j])+h*x[(j+5)%n]+g*x[(j+n-5)%n]-2.*x[j];
  };
  for(int t=0;t<=131072;t++){
   if(t%16384==0){
    Z z=0,w=0;
    for(int i=0;i<n;i++){z+=u[i];w+=v[i]*conj(phase[i]);}
    cout<<t/4<<" "<<abs(z)/n<<" "<<abs(w)/n<<"\n";
   }
   for(int i=0;i<n;i++){
    int j=i*8+(t%8);
    p[i]=2.*u[i]-p[i]+.04*(lap(u,i)+a[j]*u[i]+b[j]*v[i]);
    r[i]=2.*v[i]-r[i]+.04*(-lap(v,i)+(a[j]-C)*v[i]+b[j]*u[i]);
   }
   u.swap(p);v.swap(r);
  }
 }
}
