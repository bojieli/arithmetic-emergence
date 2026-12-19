#include <vector>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
using Z=complex<double>;
const Z I(0,1);
const double pi=acos(-1.),k=pi/6,a=.1;
template<int M> void run(int r,int s,double eps,int nh,int d,int R,int T){
 int N=R*nh,V=N*M;
 double B=k*r,beta=(a+hypot(a,B))/2,om=sqrt(1.1+2*beta+s*B*B),h=1./nh;
 vector<Z> u(V+2*M),v(V),f(V);
 double L[M][M]={};
 Z e[M][M];
 for(int j=0;j<M;j++)for(int l=0;l<M;l++){
  e[j][l]=polar(1.,2*pi*j*l/M);
  for(int m=0;m<M;m++){
   int z=min(m,M-m);
   L[j][l]-=k*k*z*z*cos(2*pi*m*(j-l)/M)/M;
  }
 }
 vector<double> h1(N),h2(N),h3(N),h4(N),lam(N);
 double norm0=0.;
 for(int i=0;i<N;i++){
  double g=exp(-beta*i*i*h*h/2);
  norm0+=(i?i:1./12)*g*g;
  lam[i]=s+.25*i*i*h*h;
  for(int j=0;j<M;j++){
   u[i*M+j]=g*(e[r][j]+eps*e[r+1][j]);v[i*M+j]=I*om*u[i*M+j];
  }
  if(i){
   h1[i]=4./3*(1+.5/i)*nh*nh;
   h2[i]=4./3*(1-.5/i)*nh*nh;
   h3[i]=-(1.+1./i)*nh*nh/12;
   h4[i]=-(1.-1./i)*nh*nh/12;
  }
 }
 auto force=[&](double *energy){
  for(int i=0;i<N;i++){
   auto U=u.data()+M*i;
   for(int j=0;j<M;j++){
    Z g=0;
    for(int l=0;l<M;l++)g+=L[j][l]*U[l];
    Z rad;
    if(i)rad=h1[i]*U[M+j]+h2[i]*U[j-M]+h3[i]*U[2*M+j]+h4[i]*U[j-(i>=2?2*M:M)]-(2.5*nh*nh)*U[j];
    else rad=double(nh*nh)*(8.*U[M+j]-U[2*M+j]-7.*U[j]);
    double W=norm(U[j]),Vloc=1.1-a*log(max(W,1.e-220));
    f[i*M+j]=rad+lam[i]*g-Vloc*U[j];
    if(energy)*energy+=(i?i:1./12)*(norm(v[i*M+j])-real(conj(U[j])*f[i*M+j])+a*W);
   }
  }
 };
 auto step=[&](double dt){
  for(int i=0;i<V;i++)u[i]+=.5*dt*v[i];
  force(nullptr);
  for(int i=0;i<V;i++){v[i]+=dt*f[i];u[i]+=.5*dt*v[i];}
 };
 double c=1/(2-cbrt(2.));
 for(int it=0;it<=T*d;it++){
  if(it%(2*d)==0){
   double E=0,Q=0,tot=0,side=0,edge=0,plus=0,minus=0;
   force(&E);
   for(int i=0;i<N;i++){
    double w=i?i:1./12;
    for(int j=0;j<M;j++){
     Q+=w*imag(conj(u[i*M+j])*v[i*M+j]);
     Z temp=0;
     for(int l=0;l<M;l++)temp+=conj(e[j][l])*u[i*M+l];
     double x=w*norm(temp)/(M*M);
     tot+=x;
     if(j!=r)side+=x;
     if(abs(j-M/2)<=1)edge+=x;
     if(j==r+1)plus+=x;
     if(j==r-1)minus+=x;
    }
   }
   cout<<it/d<<" "<<sqrt(side/norm0)<<" "<<sqrt(plus/norm0)<<" "<<sqrt(minus/norm0)<<" "<<side/tot<<" "<<edge/tot<<" "<<E/(M*norm0)<<" "<<Q/(M*norm0)<<"\n";
  }
  if(it==T*d)break;
  step(c/d);step((1-2*c)/d);step(c/d);
 }
}
int main(){
 int r,s,M,nh,d,R,T;double eps;cout<<setprecision(16);
 while(cin>>r>>s>>eps>>M>>nh>>d>>R>>T){
  if(M==16)run<16>(r,s,eps,nh,d,R,T);
  if(M==32)run<32>(r,s,eps,nh,d,R,T);
  if(M==64)run<64>(r,s,eps,nh,d,R,T);
 }
}
