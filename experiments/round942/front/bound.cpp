#include <iostream>
#include <cmath>
#include <vector>
#include <iomanip>
using namespace std;
int n,j;
vector<double> r;
double d0;
long calls,work;
double worst=1;
bool cert(double l,double h){
  ++calls;
  double x=.5*(l+h),rad=.5*(h-l);
  double y=0,z=0,v=0,d=0,Y=0,Z=0,V=0,D=0;
  for(double b:r){
     ++work;
     const double t=b*x;
     Y+=t*(2*V+t*Z)+2*b*(v+t*z);
     y+=t*(2*v+t*z)+b;
     V+=b*z+t*Z;v+=t*z;
     D+=b*Z;d+=b*z;
     Z+=x*(x*Y-2*V)+2*(x*y-v);
     z+=x*(x*y-2*v)+1;
     V-=x*Y+y;v-=x*y;
     D+=Y;d+=y;
     if(d>4*d0)break;
  }
  double a=rad*sqrt(d);
  if(1/sqrt(d)+2*rad+1e-12<1/sqrt(d0))return true;
  if(a<1 && 1-rad*abs(D)/(2*d)-a*a*(3-2*a)/((1-a)*(1-a))>sqrt(d0/d)+3e-12)return true;
  if(h-l<1e-13){cerr<<"FAIL "<<n<<' '<<j<<' '<<x<<' '<<(d-d0)/d0<<endl;return false;}
  return cert(l,x)&&cert(x,h);
}
// coefficient of Omega^2
double h4; double second(){
  double y=0,z=0,v=0,d=0,Y=0,Z=0,D=0,v3=0,Y4=0,Z4=0;h4=0;
  for(double b:r){
    Y4+=b*(2*v3+b*Z);v3+=b*Z;h4+=b*Z4;Z4+=Y-2*v3+b*(2*v+b*z);v3-=Y+b*(2*v+b*z);h4+=Y4;
    Y+=b*(2*v+b*z);y+=b;v+=b*z;
    D+=b*Z;Z+=y-2*v;v-=y;D+=Y;++z;
  }
  return D;
}
int main(){
  while(cin>>n>>j){
    r.resize(n);d0=0;
    for(int i=n-1;i>=0;i--){int q;cin>>q;r[i]=400./q;d0+=n*r[i];}
    double h2=second();
    // D/D0 coefficient bound binomial(m+3,3) times sqrt(D0)^m
    double e=min(.009/sqrt(d0),min(sqrt(h2/(3*abs(h4))),pow(h2/(300*pow(d0,4)),.25)));
    if(!(e*sqrt(d0)<.01 && e>0 && cert(e,3)))return 1;
    if(j==0)cout<<n<<" start "<<e<<" "<<h2/d0<<" "<<h2*e*e/d0<<endl;
    if(j==124){cout<<n<<" complete "<<calls<<" "<<work<<endl;calls=work=0;}
  }
}
