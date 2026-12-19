#include <cmath>
#include <complex>
#include <vector>
#include <algorithm>
#include <iostream>
using namespace std;
using Z=complex<double>;
using V=vector<Z>;
const double tau=2*acos(-1.),s=9.5,dt=1.6;
struct FFT{
 int n;
 V w;vector<int> rev;
 FFT(int n):n(n),w(n),rev(n){
  for(int i=0;i<n;i++){w[i]=polar(1.,-tau*i/n);rev[i]=rev[i/2]/2+(i%2)*n/2;}
 }
 void pass(Z*p,int stride,bool inv){
  for(int i=0;i<n;i++)if(i<rev[i])swap(p[i*stride],p[rev[i]*stride]);
  for(int m=1;m<n;m*=2){
   for(int j=0;j<m;j++){
    Z b=inv?conj(w[j*n/(2*m)]):w[j*n/(2*m)];
    for(int i=j;i<n;i+=2*m){
     auto &l=p[i*stride],&r=p[(i+m)*stride];
     Z x=l,y=b*r;l=x+y;r=x-y;
    }
   }
  }
 }
};
int fold(int i,int n){return i>n/2?i-n:i;}
double f(double r,double a,double b){double x=clamp((r-a)/(b-a),0.,1.);return x*x*x;}
struct Step{
 int n,m;
 double L,init;
 FFT fft;
 V u,phase; vector<double> loc;
 Step(int N,bool radial):n(radial?N:2*N),m(radial?n:1),L(radial?100:200),init(0),fft(n),u(n*m),phase(n*m),loc(n*m){
  double D=radial?-.2920525865590662:-.21367148672624126;
  for(int i=0;i<n*m;i++){
   int x=fold(i%n,n),y=fold(i/n,n);double r2=x*x+y*y;
   loc[i]=(radial?sqrt(r2):x)*L/n;
   u[i]=exp(-.5*pow(loc[i]/s,2));
   init+=norm(u[i]);
   phase[i]=polar(1./(n*m),-.5*D*r2*pow(tau/L,2)*dt);
  }
 }
 void transform(bool inv){
  for(int j=0;j<m;j++)fft.pass(&u[j*n],1,inv);
  if(m>1)for(int i=0;i<n;i++)fft.pass(&u[i],n,inv);
 }
 void step(){
  transform(false);for(int i=0;i<n*m;i++)u[i]*=phase[i];transform(true);
 }
 double mass(double R){double sum=0.;for(int i=0;i<n*m;i++)if(abs(loc[i])<=R)sum+=norm(u[i]);return sum/init;}
};
void test(int N,double strength,double a,double b,double c,double d){
 Step R(N,true),Z0(N,false);
 vector<double> mask(N*N);for(int i=0;i<N*N;i++)mask[i]=exp(-strength*f(R.loc[i],a,b));
 for(int t=1;t<=904;t++){
  R.step();Z0.step();
  for(int i=0;i<N*N;i++)R.u[i]*=mask[i];
  for(int i=0;i<2*N;i++)Z0.u[i]*=exp(-strength*f(abs(remainder(Z0.loc[i]-.01112329663974805*dt*t,200.)),c,d));
  if(t%226==0||t==113)cout<<N<<" "<<strength<<" "<<a<<" "<<t<<" "<<R.mass(100)<<" "<<Z0.mass(100)<<" "<<R.mass(100)*Z0.mass(100)<<" "<<R.mass(19)*Z0.mass(19)<<" "<<abs(R.u[0]*Z0.u[0])<<endl;
 }
}
int main(int argc,char**argv){
 cout.precision(12);
 int n=atoi(argv[1]);
 test(n,0,0,1,0,1);test(n,2,35,48,60,92);test(n,2,22,33,39,58);
 for(int i=2;i<argc;i++)test(n,atof(argv[i]),20,48,39,90);
}
