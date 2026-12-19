#include <complex>
#include <vector>
#include <iomanip>
#include <iostream>
#include <cmath>
using namespace std;
using Z=complex<double>;
int main(){
 const double a=.1,v=.6,g=1.25,pi=acos(-1.),k=pi/3,w=sqrt(1+3*a+k*k),V=.9,B=1-exp(-V),C=a*V*exp(-V);
 const double E=pow(pi/a,1.5)*g*(w*w+a/2),b=sqrt(E*a/pi*109395/65536.);
 cout<<setprecision(17);
 for(int n:{16,32,64,128})for(int run=0;run<=3;run++){
    int M=30*n;
    double h=1./n,dt=h/2;
    vector<Z> u(2*M+1),p(u.size()),acc(u.size());
    for(int j=0;j<=2*M;j++){
      double x=(j-M)*h,L=run==2?16.:7.;
      Z phase=polar(1.,-w*g*v*x);
      u[j]=phase*exp(-a*g*g*x*x/2);
      p[j]=u[j]*Z(a*g*g*v*x,w*g);
      if(run==1||run==2)p[j]+=phase*(b*pow(max(0.,1-pow(abs(x)-L,2)),4));
      if(run==3){
        u[j]*=1+.45*cos(2*x)*exp(-.25*x*x);
        p[j]+=Z(.4,-.2)*phase*exp(-pow(x+.7,2));
      }
    }
    auto acceleration=[&](){
      for(int j=0;j<=2*M;j++)
        acc[j]=((j==0?Z(0):u[j-1])+(j==2*M?Z(0):u[j+1])-2.*u[j])*(n*n*1.)+
          u[j]*(a*log(max(1e-300,norm(u[j])))-1-2*a-k*k);
    };
    acceleration();
    for(int i=0;i<=24*n;i++){
      double energy=0,side=0,left=0,right=0;
      for(int j=M-n;j<=M+n;j++){
         double factor=h*((j==M-n||j==M+n)?.5:1.);
         Z ux=(u[j+1]-u[j-1])*(.5*n);
         double z=norm(u[j]);
         double e=.5*(norm(p[j])+norm(ux)+(1+3*a+k*k-a*log(max(1e-300,z)))*z);
         energy+=factor*(B*e-C*z);
         side-=factor*2*C*real(conj(u[j])*p[j]);
         if(j==M-n)left=-B*real(conj(p[j])*ux);
         if(j==M+n)right=B*real(conj(p[j])*ux);
      }
      cout<<n<<" "<<run<<" "<<i*dt<<" "<<energy*pi/a<<" "<<left*pi/a<<" "<<right*pi/a<<" "<<side*pi/a<<"\n";
      if(i==24*n)break;
      for(int j=0;j<=2*M;j++){p[j]+=.5*dt*acc[j];u[j]+=dt*p[j];}
      acceleration();
      for(int j=0;j<=2*M;j++)p[j]+=.5*dt*acc[j];
    }
 }
}
