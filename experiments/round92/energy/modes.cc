#include <iostream>
#include <iomanip>
#include <vector>
#include <complex>
#include <array>
#include <cmath>
#include <algorithm>
using namespace std;
using Z=complex<double>;
using V=array<Z,5>;
const double K=.20890894205034952,C=12*(1+K),h=.2,pi=acos(-1.),A=84.79318771573914,B=A*(1-.04*(C+1-.2*log(A)));
double U[]={A,B,-B,-A,-A,-B,B,A};
double freq(int i,int n){return 2*pi*i/n;}
Z transform(int n,int start,int stride,double wave,double center,double width){
  Z r=0;
  for(int j=start;j<n;j+=stride){
    int i=j<=n/2?j:j-n;
    r+=polar(exp(-.5*pow((i*h-center)/width,2)),i*wave);
  }
  return r;
}
int main(){
  int id,m,n,ticks,top,cut;
  double s,amp,q,speed,a,b,cell[5];
  cout<<setprecision(17);
  while(cin>>id>>m>>n>>ticks>>top>>cut>>s>>amp>>q>>speed>>a>>b){
   for(auto&x:cell)cin>>x;
   int nx=floor(m*h*cut/(2*pi*s)),nz=floor(n*h*cut/(2*pi*s)+1),mid=round(q*n/(2*pi));
   vector<double> sq(ticks+1),quad(ticks+1);
   vector<Z> z(n),zp(n);
   for(int j=mid-nz;j<=mid+nz;j++){
     double wave=q-freq(j,n);
     z[(j+n)%n]=transform(n,0,1,wave,0,s);
     zp[(j+n)%n]=transform(n,0,1,wave,-h*speed,s)*Z(a,b);
   }
   for(int i=-nx;i<=nx;i++){
    double x=freq(i,m);
    V X;
    for(int l=0;l<5;l++)X[l]=amp*cell[l]*transform(m,l,5,-x,0,s);
    for(int j=-nx;j<=nx;j++){
     double y=freq(j,m);
     Z Y=transform(m,0,1,-y,0,s);
     for(int k=mid-nz;k<=mid+nz;k++){
      double w=freq(k,n);
      if(abs(w-q)>h*cut/s)continue;
      V u,p,next;
      double diag[5];
      double base=2*(3-cos(5*x)-cos(5*y)-cos(5*w))+2*K*(1-cos(w));
      Z off=polar(K,x)*(top?1.:-1.);
      for(int l=0;l<5;l++){
       u[l]=X[l]*Y*z[(k+n)%n];
       p[l]=X[l]*Y*zp[(k+n)%n];
       double t=base+K*(4-2*cos(y+2*pi*l/5));
       diag[l]=top?C-t:t;
      }
      for(int t=0;t<=ticks;t++){
       double f=-.8+.2*log(abs(U[t%8]));
       for(int l=0;l<5;l++){
        Z d=(diag[l]-f)*u[l]+off*u[(l+1)%5]+conj(off)*u[(l+4)%5];
        next[l]=2.*u[l]-p[l]-.04*d;
        sq[t]+=norm(u[l]);
        if(t%8==0)quad[t]+=.5*(norm((next[l]-p[l])/.4)+real(conj(u[l])*d));
       }
       p=u;u=next;
      }
     }
    }
   }
   double scale=.008*2.5/(double(m/5)*m*n),q0=0,p0=0;
   for(int t=0;t<=ticks;t++){
     double v=U[t%8],f=-.8+.2*log(abs(v));
     double next=(2+.04*(f-C))*q0-p0+.04*.1*sq[t]/v;
     if(!(t%8)){
       double vdot=(U[(t+1)%8]-U[(t+7)%8])/.4;
       double cross=vdot*(next-p0)/.4+(C+1-.2*log(abs(v)))*v*q0;
       cout<<id<<" "<<cut<<" "<<t<<" "<<scale*sq[t]<<" "<<scale*quad[t]<<" "<<scale*(quad[t]+cross)<<"\n";
     }
     p0=q0;q0=next;
   }
  }
}
