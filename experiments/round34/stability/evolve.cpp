#include <iostream>
#include <vector>
#include <complex>
#include <cmath>
#include <iomanip>
using namespace std;
using Z=complex<double>;
int main(){
 cout<<setprecision(16);
 for(int r: {1,2})for(int s:{0,1})for(int n:{8,16,32}){
 const int N=14*n,steps=4*n;
 double dt=1./steps,tau=acos(-1.)/6,B=r*tau,a=.1,b=(a+sqrt(a*a+B*B))/2,w=sqrt(1+a+2*b+s*B*B);
 vector<Z> u[2],old[2],tmp[2];
 vector<double> potential[2];
 for(int l=0;l<2;l++){
   double p=(r+1-2*l)*tau;
   for(int j=0;j<N;j++){
     double x=(j+.5)/n;
     u[l].push_back(l==0?exp(-b*x*x/2):0.);
     old[l].push_back(0.);tmp[l].push_back(0.);
     potential[l].push_back((a*b+p*p/4)*x*x+1+s*p*p);
   }
 }
 for(int i=0;i<=300*steps;i++){
   if(i%steps==0){
     double normsq=0;
     for(int j=0;j<N;j++)normsq+=(j+.5)*(norm(u[0][j])+norm(u[1][j]));
     cout<<r<<" "<<s<<" "<<n<<" "<<i/steps<<" "<<sqrt(normsq)/n<<"\n";
   }
   Z coupling=polar(a,2*w*i*dt);
   for(int l=0;l<2;l++)for(int j=0;j<N;j++){
     Z z=u[l][j],L=j?u[l][j-1]:0.,R=j+1<N?u[l][j+1]:0.;
     Z acc=((R-z)*(j+1.)+(L-z)*double(j))*(n*n/(j+.5))-potential[l][j]*z+coupling*conj(u[1-l][j]);
     tmp[l][j]=i?2.*z-old[l][j]+dt*dt*acc:z*(1.+Z(0,w*dt))+.5*dt*dt*acc;
   }
   for(int l=0;l<2;l++){u[l].swap(old[l]);u[l].swap(tmp[l]);}
 }
}
}
