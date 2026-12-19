#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
#include <complex>
#include <algorithm>
using namespace std;
using V=vector<double>; using C=complex<double>;
struct Grid{
 int L,n,a,size; double h;
 V w,ksq,m,p,f,u;
 vector<C> root,tmp;vector<int> rev;
 Grid(int L,int n,double M,bool homogeneous=false):L(L),n(n),a(n/2+1),size(a*a*a),h(double(L)/n),w(size),ksq(size),m(size),p(size,1),f(p),u(size),root(n),tmp(n),rev(n){
  for(int i=0;i<n;i++){root[i]=polar(1.,-2*M_PI*i/n);rev[i]=rev[i/2]/2+(i%2)*n/2;}
  auto mult=[&](int i){return i==0||i==a-1?1:2;};
  for(int j=0;j<size;j++){
    int x=j%a,y=j/a%a,z=j/a/a,b=x*x+y*y+z*z;
    w[j]=mult(x)*mult(y)*mult(z)*h*h*h;
    ksq[j]=pow(2*M_PI/L,2)*b;
    m[j]=homogeneous?1:exp(-b*h*h);
  }
  double c=M/sum(m);for(double &v:m)v*=c;
 }
 double sum(const V&v){long double s=0;for(int i=0;i<size;i++)s+=w[i]*v[i];return s;}
 void dct(V&v,int i,int d){
  for(int j=0;j<n;j++)tmp[rev[j]]=v[i+d*min(j,n-j)];
  for(int j=1;j<n;j*=2)for(int k=0;k<n;k+=2*j)for(int l=0;l<j;l++){
   C t=tmp[k+j+l]*root[l*(n/(2*j))];tmp[k+j+l]=tmp[k+l]-t;tmp[k+l]+=t;
  }
  for(int j=0;j<a;j++)v[i+d*j]=tmp[j].real();
 }
 void transform(V&v){
  for(int d=1;d<size;d*=a)for(int b=0;b<size;b+=d*a)for(int j=b;j<b+d;j++)dct(v,j,d);
 }
 void spectral(V&v,bool inverse){
  transform(v); v[0]=0;
  for(int i=1;i<size;i++)v[i]*=-(inverse?1/ksq[i]:ksq[i])/(n*n*n);
  transform(v);
 }
 double distance(bool rate){
   V q(a);for(int i=0;i<a;i++)q[i]=p[i]*(rate?f[i]:p[i]);dct(q,0,1);
   double s=2*q[0];for(int j=1;j<a;j++){double k=2*M_PI*j/L;s+=(j==a-1?1:2)*q[j]*sin(2*k)/k;}return s/n;
 }
 void solve(double M){
  double H2=0,k=0;V fifth(size),vol(size);
  cout<<setprecision(16)<<M<<" "<<L<<" "<<n;
  for(int mode=0;mode<2;mode++){
    V &y=mode?f:p;
    for(int it=0;it<15;it++){
      for(int i=0;i<size;i++){
        double t=p[i],s=t*t*t*t;
        fifth[i]=s*t;vol[i]=s*t*t;
        u[i]=mode?(3.75*H2*s+2*M_PI*m[i]/(t*t))*f[i]:-2*M_PI*m[i]/t;
      }
      double ratio=sum(u)/sum(fifth);
      if(mode)k=ratio;else H2=-ratio/.75;
      for(int i=0;i<size;i++)u[i]-=ratio*fifth[i];
      spectral(u,true);
      double c=1;
      if(mode){
        long double s=0;for(int i=0;i<size;i++)s+=w[i]*(vol[i]-u[i]*fifth[i]); c=s/sum(fifth);
      }
      double d=0;
      for(int i=0;i<size;i++){double t=c+u[i];d=max(d,abs(y[i]-t));y[i]=t;}
      if(d<4e-16)break;
    }
    for(int i=0;i<size;i++)u[i]=y[i]-1;
    spectral(u,false);double resid=0;
    for(int i=0;i<size;i++){
      double t=p[i],rhs=mode?(3.75*H2*fifth[i]/t+2*M_PI*m[i]/(t*t))*f[i]-k*fifth[i]:.75*H2*fifth[i]-2*M_PI*m[i]/t;
      resid=max(resid,abs(u[i]-rhs));
    }
    cout<<" "<<resid;
  }
  for(int i=0;i<size;i++)u[i]=m[i]*f[i]/p[i];
  auto N=[&](int i){return f[i]/p[i];};
  cout<<" "<<sqrt(H2)<<" "<<k<<" "<<(3*H2+4*M_PI*sum(u)/sum(vol))/k-1<<" "<<N(0)<<" "<<N(int(2/h))<<" "<<N(n/4)<<" "<<distance(false)<<" "<<distance(true)*sqrt(H2);
  for(int i=0;i<size;i++)u[i]=-4*M_PI*m[i];
  spectral(u,true);
  cout<<" "<<u[0]<<" "<<u[0]-u[int(2/h)]<<endl;
 }
};
int main(){
 Grid(16,32,.01,true).solve(.01);
 for(double M:{.01,1e-5})for(int L:{16,32,64})for(int r:{2,4,8}){
  if(r==8&&(L!=16||M<.01))continue;
  Grid(L,L*r,M).solve(M);
 }
}
