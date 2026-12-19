#include <iostream>
#include <iomanip>
#include <vector>
#include <complex>
#include <algorithm>
#include <array>
#include <cassert>
using namespace std;
using Z=complex<double>;
constexpr double K=.20890894205034952,C=12*(1+K);
int main(){
 cout<<setprecision(17);
 int n,mode;
 double phi,q,ar,ai;
 while(cin>>n>>mode>>phi>>q>>ar>>ai){
  vector<double>a(n*8),b(n*8);
  for(int i=0;i<n*8;i++){
   double g,h;cin>>g>>h;
   double x=-.8+.2*log(abs(g+h)),y=-.8+.2*log(abs(g-h));
   a[i]=(x+y)*.5;b[i]=(x-y)*.5;
  }
  vector<Z> u(n),v(n),p(n),r(n);
  for(int i=0;i<n;i++){u[i]=polar(1.,q*i);p[i]=u[i]*Z(ar,ai);}
  auto lap=[&](const auto&z,int i){
   return K*(z[(i+1)%n]+z[(i+n-1)%n]-2.*z[i])+z[(i+5)%n]+z[(i+n-5)%n]-2.*z[i];
  };
  for(int t=0;t<=4096;t++){
   cout<<u[0].real()<<" "<<u[0].imag()<<" "<<v[0].real()<<" "<<v[0].imag()<<" "<<u[n/2].real()<<" "<<u[n/2].imag()<<" "<<v[n/2].real()<<" "<<v[n/2].imag()<<"\n";
   for(int i=0;i<n;i++){
    int h=i*8+(t%8);
    p[i]=2.*u[i]-p[i]+.04*(lap(u,i)+a[h]*u[i]+b[h]*v[i]);
    r[i]=2.*v[i]-r[i]+.04*(-lap(v,i)+(a[h]-C)*v[i]+b[h]*u[i]);
   }
   u.swap(p);v.swap(r);
  }
 }
}
