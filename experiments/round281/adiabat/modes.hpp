#include <array>
#include <algorithm>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <vector>
#include <cassert>
using namespace std;
using Z=complex<double>;
using V=array<Z,5>;
using F=array<double,5>;
using M=array<V,5>;
constexpr double tau=6.283185307179586476925286766559;
constexpr double K=.20890894205034952;
const double eta=1+.04*(.2*log(84.79318771573914)-.8);
const double drive[]={1+eta,1+1/eta,1+1/eta,1+eta};
Z inner(const V&a,const V&b){Z s{};for(int j=0;j<5;j++)s+=conj(a[j])*b[j];return s;}
struct Spectrum{F val;M v;double residual=0;};
struct Phase{
 double x,y,L5;
 Z fw,bw;
 F diag;
 Phase(int r,double t,int kind){
  if(kind==1)t=0;
  x=.22*r*cos(t);y=kind==2?0.:.22*r*sin(t);
  L5=4-2*cos(5*x)-2*cos(5*y);
  fw=polar(1.,x);bw=conj(fw);
  for(int j=0;j<5;j++)diag[j]=4-2*cos(y+r*tau*j/5);
 }
 V apply(const V&a)const{
  V z;for(int j=0;j<5;j++)z[j]=diag[j]*a[j]-fw*a[(j+1)%5]-bw*a[(j+4)%5];return z;
 }
 Spectrum eig()const{
  M a{},v{};
  for(int i=0;i<5;i++){
   a[i][i]=diag[i];a[i][(i+1)%5]=-fw;a[i][(i+4)%5]=-bw;v[i][i]=1.;
  }
  for(int iter=0;iter<25;iter++){
   double res=0;
   for(int i=0;i<4;i++)for(int j=i+1;j<5;j++){
    double rho=abs(a[i][j]);res=max(res,rho);if(rho<2e-16)continue;
    Z d=conj(a[i][j])/rho;
    double x=real(a[i][i]),y=real(a[j][j]),b=(y-x)/(2*rho);
    double t=copysign(1.,b)/(abs(b)+sqrt(1+b*b)),c=1/sqrt(1+t*t),s=t*c;
    for(int k=0;k<5;k++){
     if(k!=i&&k!=j){
      Z u=a[k][i],w=a[k][j]*d;
      a[k][i]=c*u-s*w;a[k][j]=s*u+c*w;
      a[i][k]=conj(a[k][i]);a[j][k]=conj(a[k][j]);
     }
     Z u=v[k][i],w=v[k][j]*d;
     v[k][i]=c*u-s*w;v[k][j]=s*u+c*w;
    }
    a[i][j]=a[j][i]=0.;a[i][i]=x-t*rho;a[j][j]=y+t*rho;
   }
   if(res<5e-16)break;
  }
  array<int,5> order={0,1,2,3,4};
  sort(order.begin(),order.end(),[&](int i,int j){return real(a[i][i])<real(a[j][j]);});
  Spectrum out;
  for(int i=0;i<5;i++){
   out.val[i]=real(a[order[i]][order[i]]);
   for(int j=0;j<5;j++)out.v[i][j]=v[j][order[i]];
   V z=apply(out.v[i]);
   for(int j=0;j<5;j++)out.residual=max(out.residual,abs(z[j]-out.val[i]*out.v[i][j]));
  }
  assert(out.residual<5e-13);
  return out;
 }
};
struct Wave{
 double theta;
 Z ratio;
 Wave(double sigma,double l5,int n){
  double k=K/(n*n),w=k*sigma+(1+K-k)*l5;
  double a=1,b=0,c=0,d=1;
  for(double f:drive){
   double A=(f-.04*w)*a-c,B=(f-.04*w)*b-d;
   c=a;d=b;a=A;b=B;
  }
  double z=.5*(a+d);
  assert(b<0 && abs(z)<1);
  theta=acos(z);ratio=Z(z-a,-sin(theta))/b;
  assert(abs(abs(ratio)-1)<1e-9);
 }
};
