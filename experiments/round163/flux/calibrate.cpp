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
 int n,r,N,W,T,R; double sx,s,q,vel,ar,ai,cell[5];
 cin>>K;for(auto&f:F)cin>>f;
 while(cin>>n>>r>>N>>W>>T>>R>>sx>>s>>q>>vel>>ar>>ai){
  for(double&a:cell)cin>>a;
  double k=K/(n*n),H=1+K-k,dx=.2/n;
  vector<Z> z(2*R+1),p=z,ctr(T+1);
  vector<double> L(z.size());
  for(int j=0;j<=2*R;j++){
    double w=(j-R+round(q*W/tau))*tau/W;
    L[j]=4*k*pow(sin(w*.5),2)+4*H*pow(sin(w*2.5),2);
    for(int i=1-W/2;i<=W/2;i++){
      double e=exp(-.5*pow(dx*i/s,2)),d=exp(-.5*pow(dx*(i+vel)/s,2));
      z[j]+=polar(e,(q-w)*i)/sqrt(double(W));
      p[j]+=polar(d,(q-w)*i)*Z(ar,ai)/sqrt(double(W));
    }
  }
  for(int j=-R;j<=R;j++){
    double x=tau*j/N;
    Matrix m={};Cell y={};
    for(int i=0;i<5;i++){
      m[i][i]=k*(4-2*cos(tau*r*i/5))+4*H*pow(sin(2.5*x),2);
      m[i][(i+1)%5]=-polar(k,x);m[i][(i+4)%5]=-polar(k,-x);
    }
    for(int i=1-N/2;i<=N/2;i++) {
      int b=(N+i)%5;
      double g=abs(dx*i)/sx;
      double cut=g>=3?0.:g<=2?1.:pow(cos(pi*.5*(g-2)),2);
      y[b]+=cell[b]*polar(cut*exp(-.5*g*g),-x*i)/sqrt(N/5.);
    }
    auto vals=diagonalize(m,y);
    for(auto mode:vals){
      vector<Z> a=z,b=p;
      vector<Op> mat;
      for(auto l:L)mat.push_back(block(l+mode.val,n));
      for(int t=0;t<=T;t++){
        Z h=0.;
        for(int u=1;u<=2*R;u++)h+=conj(a[u])*b[u-1]-conj(b[u])*a[u-1];
        ctr[t]+=mode.weight*h/Z(0.,2.);
        for(int u=0;u<=2*R;u++){
          Op z=mat[u];Z v=a[u],w=b[u];
          a[u]=z.a*v+z.b*w;b[u]=z.c*v+z.d*w;
        }
      }
    }
  }
  double sx=0.,xx=0.;
  for(int t=0;t<=T;t++){
    sx+=(t-T*.5)*arg(ctr[t]);xx+=pow(t-T*.5,2);
  }
  cout<<sx/xx*W*dx/(.8*tau)<<endl;
 }
}
