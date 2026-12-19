#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
using Vec=vector<double>;
double eval(const Vec& u,double x,int s){
 int k=floor(x),N=u.size();
 double sum=0;
 for(int i=k-s+1;i<=k+s;i++){
   double c=1.;
   for(int j=k-s+1;j<=k+s;j++)if(i!=j)c*=(x-j)/(i-j);
   sum+=u[(i+N)%N]*c;
 }
 return sum;
}
int main(){
 cout<<setprecision(16);
 int m,N,T;double A,k;
 while(cin>>m>>N>>T>>A>>k){
 const double dt=.2,a=.1;
 Vec u(N),old(N),next(N),E(N);
 double lam=m+a-a*log(A*A)+2*(1-cos(k)),omega=sqrt(lam*(1-.01*lam)),v=sin(k)/omega;
 auto F=[&](int i){
   double q=u[i];
   return u[(i+1)%N]+u[(i+N-1)%N]-(m+2)*q+(q?a*q*2*log(abs(q)):0.);
 };
 for(int i=0;i<N;i++){
   double x=i-N/2;
   u[i]=A*exp(-.5*a*x*x)*cos(k*x);
 }
 for(int i=0;i<N;i++){
   double x=i-N/2,p=a*v*x*u[i]+A*exp(-.5*a*x*x)*omega*sin(k*x);
   old[i]=u[i]-dt*p+.5*dt*dt*F(i);
 }
 for(int j=0;j<=5*T;j++){
   double total=0,cent=0,win=0;
   for(int i=0;i<N;i++){
     next[i]=2*u[i]-old[i]+dt*dt*F(i);
     double p=(next[i]-old[i])/(2*dt),q=u[i];
     double e= p*p+q*q*(m+a-a*log(max(1e-300,q*q)))+.5*(pow(q-u[(i+1)%N],2)+pow(q-u[(i+N-1)%N],2));
     E[i]=e;total+=e;cent+=i*e;
   }
   cent/=total;
   for(int i=0;i<N;i++)if(abs(i-cent)<=7)win+=E[i];
   cout<<j*dt<<" "<<total*.5<<" "<<cent-N/2<<" "<<win/total<<" "<<eval(u,cent,4)<<" "<<eval(u,cent,2)<<"\n";
   old.swap(u);u.swap(next);
 }
 }
}
