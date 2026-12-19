#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <complex>
using namespace std;
using Z=complex<double>;
constexpr double L=150;
double sinc(double x){return x==0?1.:sin(x)/x;}
double rad(double k,double width,int n){
 double total=0,a=3.*width/n;
 for(int j=1;j<n;j++){
   double x=3.*j/n,r=j*a,t=x<=2.5?1.:.5+.5*cos(2*M_PI*(x-2.5));
   total+=(j%2?4.:2.)*r*r*exp(-x*x)*t*t*sinc(k*r);
 }
 return total*4*M_PI*a/3;
}
int main(){
 int cutoff,num;double alpha,beta,rho,W,mu,h;
 cin>>cutoff>>num>>alpha>>beta>>rho>>W>>mu>>h;
 vector<int> count(2*cutoff*cutoff+1);
 for(int x=-cutoff;x<=cutoff;x++)for(int y=-cutoff;y<=cutoff;y++)count[x*x+y*y]++;
 vector<double> coef(3*cutoff*cutoff+1);
 double norm=rad(0.,5.,num);
 for(int l=0;l<int(coef.size());l++){
  double k=2*M_PI*sqrt(double(l))/L;
  coef[l]=.05*.05*rad(k,12.,num)*rad(k,5.,num)/norm/(L*L*L);
 }
 cout<<setprecision(17);
 for(int sub:{8,16,32})for(int m=0;m<=3;m++)for(int direction:{1,-1}){
  double v=.2*m*sqrt(W),a0=.5*mu*h,ratio=1-v*v/(alpha*W);
  double omega2=alpha*mu/ratio;
  v=direction*v/sqrt(1.-omega2/(4.*sub*sub));
  for(int d:{-30,-24,24,30}){
   long double total=0.;
   for(int z=1;z<=cutoff;z++){
    double w=2*M_PI*z/L,u=w*v;
    Z a=8.*sinc(4*u)*exp(Z(0.,-60*u));
    Z derivative=Z(0.,w)*exp(Z(0.,w*d));
    for(int j=0;j<int(count.size());j++)if(count[j]){
     int l=j+z*z;
     double b=2*M_PI/L*sqrt(alpha*W*l),s=8*sinc(4*b);
     Z evolution=(a-Z(s*cos(60*b),-u/b*s*sin(60*b)))/(b*b-u*u);
     total+=count[j]*2.*real(derivative*evolution)*coef[l];
    }
   }
   double y=double(total)*.032*.032*rho*W*beta*beta/alpha*a0;
   cout<<sub<<" "<<direction<<" "<<m<<" "<<d<<" "<<y/ratio<<" "<<y<<" "<<ratio<<"\n";
  }
 }
}
