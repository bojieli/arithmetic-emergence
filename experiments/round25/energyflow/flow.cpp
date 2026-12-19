#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
using Z=complex<double>;
int main(){
 int n,r,s,d,common; double eps,a,seed;
 cout<<setprecision(16);
 while(cin>>n>>r>>s>>d>>eps>>a>>seed>>common){
 double h=12./n,b=1.3,pi=acos(-1.);
 int stride=d*n/12;
 double dt=1./stride;
 vector<Z> u(n),p(n),e(n),f(n),g(n);
 auto w=[&](int k){return sqrt(b+pow(2*sin(pi*k/n)/h,2));};
 for(int j=0;j<n;j++){
 double x=2*pi*j/n;e[j]=polar(1.,r*x);f[j]=polar(1.,s*x);g[j]=e[j]*f[j];
 Z L=common==2?0.:e[j],R=common==3?0.:f[j];
 u[j]=seed+eps*(L+R);
 p[j]=Z(0,1)*(common==1?w(0)*u[j]:seed*w(0)+eps*(w(r)*L+w(s)*R));
 }
 auto kick=[&](double t){
 for(int j=0;j<n;j++){
 double rho=norm(u[j]);Z acc=(u[(j+1)%n]+u[(j+n-1)%n]-2.*u[j])/(h*h);
 if(rho>0)acc+=(a*log(rho)-b)*u[j];
 p[j]+=t*acc;
 }};
 auto drift=[&](double t){for(int j=0;j<n;j++)u[j]+=t*p[j];};
 double A=1./(2.-cbrt(2.)),B=1.-2.*A;
 double work=0,prev=0,odd=0;
 for(int step=0;step<=24*stride;step++){
 Z U=0,P=0,F=0;
 for(int j=0;j<n;j++){
 U+=conj(g[j])*u[j];P+=conj(g[j])*p[j];
 if(norm(u[j])>0)F+=conj(g[j])*u[j]*log(norm(u[j]));
 }
 double power=a*real(conj(P)*F)/(n*n);
 if(step%2)odd=power;
 else{if(step)work+=dt/3*(prev+4*odd+power);prev=power;}
 if(step%(stride/4)==0){
 double H=0,Q=0,M=0,V=0;
 for(int j=0;j<n;j++){
 double rho=norm(u[j]);M+=rho;
 H+=norm(p[j])+norm((u[(j+1)%n]-u[j])/h)+b*rho;
 if(rho>0)V+=rho*(1-log(rho));
 Q+=imag(conj(u[j])*p[j]);
 }
 cout<<step*dt<<" "<<H/(2*n)<<" "<<V*a/(2*n)<<" "<<Q/n<<" "<<M/n<<" "<<work;
 auto record=[&](int k){
 Z X=0,Y=0;
 for(int j=0;j<n;j++){Z m=polar(1.,-2*pi*k*j/n);X+=m*u[j];Y+=m*p[j];}
 cout<<" "<<(norm(Y)+norm(X)*pow(w(k),2))/(2*n*n)<<" "<<norm(X)/(n*n);
 };
 for(int k:{0,r,s,r+s,-r,-s,-r-s})record(k);
 cout<<"\n";
 }
 if(step==24*stride)break;
 kick(.5*A*dt);drift(A*dt);kick(.5*(A+B)*dt);drift(B*dt);kick(.5*(A+B)*dt);drift(A*dt);kick(.5*A*dt);
 }
 }
}
