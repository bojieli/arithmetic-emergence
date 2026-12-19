#include <array>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <algorithm>
#include <cassert>
#include <vector>
using namespace std;
using Z=complex<double>;
constexpr double pi=3.14159265358979323846, tau=2*pi, dt=.2;
struct Mode {double val,weight;};
using Cell=array<Z,5>;
using Matrix=array<Cell,5>;
using Set=array<Mode,5>;
double K,F[4],G[4];
Set diagonalize(Matrix m,Cell y) {
  for(int it=0;it<12;it++){
    double biggest=0;
    for(int i=0;i<4;i++)for(int j=i+1;j<5;j++){
      double r=abs(m[i][j]);
      if(r<2e-17)continue;
      biggest=max(biggest,r);
      Z phase=conj(m[i][j])/r;
      double a=m[i][i].real(),b=m[j][j].real(),x=(b-a)/(2*r);
      double t=copysign(1.,x)/(abs(x)+hypot(1.,x)),c=1/sqrt(1+t*t),s=c*t;
      for(int k=0;k<5;k++)if(k!=i&&k!=j){
        Z u=m[k][i],v=m[k][j]*phase;
        m[k][i]=c*u-s*v;m[k][j]=s*u+c*v;
        m[i][k]=conj(m[k][i]);m[j][k]=conj(m[k][j]);
      }
      m[i][i]=a-r*t;m[j][j]=b+r*t;m[i][j]=m[j][i]=0;
      Z u=y[i],v=y[j]*conj(phase);
      y[i]=c*u-s*v;y[j]=s*u+c*v;
    }
    if(biggest<1e-15)break;
    assert(it<11);
  }
  Set out;
  for(int i=0;i<5;i++)out[i]={m[i][i].real(),norm(y[i])};
  return out;
}
// Direct product for 4n steps maps the two launch slices to the next readout.
struct Op {double a,b,c,d;};
Op block(double l,int n){
  double a=1,b=0,c=0,d=1;
  for(int i=0;i<4*n;i++){
    double t=2+.04*(F[i%4]-l);
    double aa=t*a-c,bb=t*b-d;c=a;d=b;a=aa;b=bb;
  }
  return {a,b,c,d};
}
int main(){
 cout<<setprecision(17);
 int n,r,N,W; double sx,s,q,ar,ai,dr,di,cell[5];
 cin>>K;for(auto&f:F)cin>>f;
 while(cin>>n>>r>>N>>W>>sx>>s>>q>>ar>>ai>>dr>>di){
  for(double&a:cell)cin>>a;
  double k=K/(n*n),H=1+K-k,dx=.2/n;
  vector<Mode> longitudinal;
  for(int j=0;j<W;j++){
    double w=tau*j/W;
    // The negative-going mode is the reflection. The cross term is imaginary.
    double y=0;for(int i=0;i<=W/2;i++){
      double amplitude=exp(-.5*pow(dx*i/s,2));
      y+=(i==0||i==W/2?1:2)*amplitude*cos((q*dx-w)*i);
    }
    double weight=(y*y+pow(exp(-.5*pow(dx*(W/2)/s,2))*sin((q*dx-w)*(W/2)),2))/W;
    if(weight>1e-23)longitudinal.push_back({4*k*pow(sin(w*.5),2)+4*H*pow(sin(w*2.5),2),weight});
  }
  long double norm0=0,spatial=0,energy=0,A=0,negative=0;
  for(int j=0;j<N/5;j++){
    double x=tau*j/N;
    Matrix m={};Cell y={};
    for(int i=0;i<5;i++){
      m[i][i]=k*(4-2*cos(tau*r*i/5))+4*H*pow(sin(2.5*x),2);
      m[i][(i+1)%5]=-polar(k,x);m[i][(i+4)%5]=-polar(k,-x);
    }
    for(int i=-N/2;i<N/2;i++){
      int b=(N+i)%5;
      double g=abs(dx*i)/sx;
      if(g>=3)continue;
      double cut=g<=2?1.:pow(cos(pi*.5*(g-2)),2);
      y[b]+=cell[b]*polar(cut*exp(-.5*g*g),-x*i)/sqrt(N/5.);
    }
    for(auto mode:diagonalize(m,y))for(auto l:longitudinal){
      double lambda=l.val+mode.val,weight=l.weight*mode.weight;
      auto [a,b,c,d]=block(lambda,1);
      double theta=acos((a+d)/2);
      Z z=(polar(1.,-theta)-a)/b;
      assert(z.imag()>0 && theta>0);
      Z v=Z(dr,di), up=(Z(ar,ai)-v*conj(z))/(z-conj(z));
      double pos=norm(up),neg=norm(v-up);
      double e=theta/(4*dx)*(z.imag()/dx)*weight;
      norm0+=weight;spatial+=lambda*weight;energy+=e*(pos+neg);negative+=e*neg;
      A+=(pos-neg)*z.imag()/dx*weight;
    }
  }
  cout<<norm0<<" "<<spatial<<" "<<energy<<" "<<A<<" "<<negative<<endl;
 }
}
