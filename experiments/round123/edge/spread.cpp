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
struct Accum {
  long double action=0,energy=0,neg=0,weight=0,density=0,incoherent=0,om=0;
  void add(double l,double x,Z u,Z p,int M) {
    double h[4],a=1,b=0,c=0,d=1;
    for(int j=0;j<4;j++){
      h[j]=2+.04*(F[j]-l);
      double aa=h[j]*a-c,bb=h[j]*b-d;
      c=a;d=b;a=aa;b=bb;
    }
    double co=.5*(a+d);
    assert(abs(co)<1);
    double alpha=acos(co),sn=sin(alpha),omega=alpha/.8;
    Z pm=(Z(co,-sn)-a)/b;
    double A=pm.imag()/dt;
    assert(A>0);
    Z cp=(p-conj(pm)*u)/(pm-conj(pm)),cm=u-cp;
    double positive=x*A*norm(cp),negative=x*A*norm(cm);
    action+=positive-negative;energy+=omega*(positive+negative);neg+=omega*negative;
    weight+=x*norm(u);om+=x*norm(u)*l;
    Z un=1.,pr=pm,cross=0.;
    double z=0.;
    for(int j=0;j<4;j++){
      z+=G[j]*norm(un);
      cross+=G[j]*un*un;
      Z next=h[j]*un-pr;pr=un;un=next;
    }
    Z geometric=polar(1.,-(M-1)*alpha)*(sin(M*alpha)/(M*sn));
    double steady=(norm(cp)+norm(cm))*z;
    density+=.25*x*l*(steady+2*real(cp*conj(cm)*cross*geometric));
    incoherent+=.25*x*l*steady;
  }
  void display(){cout<<" "<<action<<" "<<energy<<" "<<neg<<" "<<weight<<" "<<density<<" "<<incoherent<<" "<<om;}
};
double lambda(double p){return 4*K*pow(sin(.5*p),2)+4*pow(sin(2.5*p),2);}
int main(){
  int id,N,r,steps,high;
  double q,s,amp,v,pre,pi0,cell[5];
  cin>>K;for(auto&f:F)cin>>f;for(auto&g:G)cin>>g;
  cout<<setprecision(17);
  while(cin>>id>>high>>N>>r>>steps>>q>>s>>amp>>v>>pre>>pi0){
    for(auto&x:cell)cin>>x;
    constexpr int R=12;
    Cell X[2*R+1]={};
    double Y[2*R+1]={},L[2*R+1];
    Z W[2*R+1]={},P[2*R+1]={};
    const double k=tau/N;
    for(int i=0;i<=2*R;i++){
      double p=(i-R)*k,w=(i-R+round(q/k))*k;
      L[i]=lambda(w);
      Z yy=0.;
      for(int x=1-N/2;x<=N/2;x++){
        int j=(x+N)%5;
        double e=exp(-.5*pow(dt*x/s,2)),d=exp(-.5*pow(dt*(x+v)/s,2));
        Z t=polar(e,-p*x);
        X[i][j]+=t*cell[j]/sqrt(N/5.);
        yy+=t;
        W[i]+=polar(e,(q-w)*x)/sqrt(double(N));
        P[i]+=polar(d,(q-w)*x)*Z(pre,pi0)/sqrt(double(N));
      }
      Y[i]=norm(yy)/N;
    }
    Accum full,cut;
    for(int ix=0;ix<=2*R;ix++)for(int iy=0;iy<=2*R;iy++){
      double x=(ix-R)*k,y=(iy-R)*k;
      Matrix m={};
      for(int j=0;j<5;j++){
        m[j][j]=K*(4-2*cos(y+tau*r*j/5))+4*(pow(sin(2.5*x),2)+pow(sin(2.5*y),2));
        m[j][(j+1)%5]=-polar(K,x);m[j][(j+4)%5]=-polar(K,-x);
      }
      auto modes=diagonalize(m,X[ix]);
      for(auto mode:modes)for(int iw=0;iw<=2*R;iw++){
        double x=amp*amp*Y[iy]*mode.weight;
        full.add((high?12*(1+K)-mode.val-L[iw]:mode.val+L[iw]),x,W[iw],P[iw],steps/4);
        if(max({abs(ix-R),abs(iy-R),abs(iw-R)})<=9)
          cut.add((high?12*(1+K)-mode.val-L[iw]:mode.val+L[iw]),x,W[iw],P[iw],steps/4);
      }
    }
    cout<<id<<" "<<r;full.display();cut.display();cout<<endl;
  }
}
