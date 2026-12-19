#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>
using namespace std;
using Z=complex<double>;
int main(){
 int N,L,d,launch,T;double eps;
 cout<<setprecision(16);
 while(cin>>N>>L>>d>>launch>>eps>>T){
 double h=double(L)/N,dt=1./d,b=1.3,a=.1,w=sqrt(b);
 vector<Z> u(N),p(N);vector<vector<Z>> phase(13,vector<Z>(N));
 for(int j=0;j<N;j++){
 for(int k=-6;k<=6;k++)phase[k+6][j]=polar(1.,2*acos(-1.)*k*j/N);
 u[j]=1.;
 for(int k=1;k<=6;k++)if(launch&(1<<k))u[j]+=eps*phase[6+k][j];
 p[j]=Z(0,w)*u[j];
 }
 auto kick=[&](double dt){
 for(int j=0;j<N;j++){
 double g=norm(u[j]);
 p[j]+=dt*((u[(j+1)%N]+u[(j+N-1)%N]-2.*u[j])/(h*h)+(g>0?a*log(g)-b:0.)*u[j]);
 }};
 auto drift=[&](double dt){for(int j=0;j<N;j++)u[j]+=dt*p[j];};
 double A=1/(2.-cbrt(2.)),B=1-2*A;
 for(int i=0;i<=T*d;i++){
 if(i%d==0){
 double E=0,Q=0,M=0,H=0;
 for(int j=0;j<N;j++){
 double g=norm(u[j]);
 M+=g;H+=g*g;
 E+=norm(p[j])+norm((u[(j+1)%N]-u[j])/h)+(g>0?g*(b+a-a*log(g)):0);
 Q+=imag(conj(u[j])*p[j]);
 }
 cout<<i/d<<" "<<E/(2*N)<<" "<<Q/N<<" "<<H*N/(M*M);
 for(int k=-6;k<=6;k++){
 Z c=0;
 for(int j=0;j<N;j++)c+=u[j]*conj(phase[k+6][j]);
 cout<<" "<<norm(c)/(N*M);
 }
 cout<<"\n";
 }
 if(i==T*d)break;
 kick(A*dt/2);drift(A*dt);kick((A+B)*dt/2);drift(B*dt);kick((A+B)*dt/2);drift(A*dt);kick(A*dt/2);
 }
 }
}
