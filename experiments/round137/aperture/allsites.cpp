#include <complex>
#include <cmath>
#include <vector>
#include <cstdio>
using namespace std;
using Z=complex<double>;
struct W {double h; Z hk;};
int main(){
 int n,d;
 const double delta=2*acos(-1.)/5;
 while(fread(&n,4,1,stdin)==1&&fread(&d,4,1,stdin)==1){
  vector<double> v(4*n); if(fread(v.data(),8,4*n,stdin)!=4*n)return 1;
  for(int R:{2,4}){
   int m=R*5*d;vector<W> w;
   for(int j=-m;j<m;j++){
    double h=pow(cos(acos(-1.)*j/(2*m)),16);
    w.push_back({h,polar(h,-delta*((j%5+5)%5))});
   }
   for(int i=0;i<n;i++){
    Z A{},B{},V{};
    int ix=(i+n-m)%n;
    for(auto x:w){
     const double *y=v.data()+4*ix;
     Z f{y[2],y[3]};
     A+=x.h*f;B+=x.hk*f;V+=x.hk*y[0];
     if(++ix==n)ix=0;
    }
    Z z=V*A*conj(B);
    int p=(3*int(round(arg(z*z)/delta))+10)%5;
    bool refs=min(abs(A),abs(B))*.005/d>1e-6;
    for(double t:{1e-12,1e-10})putchar(refs&&abs(V)*.01/d>t?p:5);
   }
  }
 }
}
