#include <vector>
#include <iostream>
#include <complex>
#include <cmath>
#include <iomanip>
using namespace std;
using Z=complex<double>;
int main(){
 const int N=4800;
 const double e=.125,h=.025,r=1+.04*(.2*log(84.79318771573914)-.8),
 g[]={1,r,r,1},H=pow((1+1/r)/2,2),k0=.20890894205034952,k=k0/64,w=1+k0-k,
 c2=H*(1+k0)*(1+r*r)/2,c=sqrt(c2),ell=(5-sqrt(5.))/2,mass=sqrt(H*(1+r*r)*.5*k0*ell);
 const Z I(0,1);
 for(double wave:{0.,.1}){
  vector<Z> u(N),p(N);
  double om=hypot(mass,c*wave),vel=c2*wave/om,chirp=-om*om*om/(30*c*mass*mass);
  for(int i=0;i<N;i++){
   double Y=h*(i-N/2)+vel*30/c;
   if(abs(Y)>=18)continue;
   double f=pow(cos(M_PI*Y/36),2),df=-M_PI/36*sin(M_PI*Y/18);
   Z a=polar(1.,wave*Y+.5*chirp*Y*Y);
   u[i]=f*a;p[i]=(-I*(om+vel*chirp*Y)*f-vel*df)*a/H;
  }
  for(auto ptr:{&u,&p})for(int j=0;j<24;j++){
   vector<Z> tmp(N);
   for(int i=0;i<N;i++)for(int l=-2;l<=2;l++)tmp[i]+=.2*(*ptr)[(i+N+l)%N];
   ptr->swap(tmp);
  }
  for(int j=0;j<1200;j++){
   double z=h*g[j%4]*g[j%4]/(e*e)*(j?1.:.5);
   for(int i=0;i<N;i++)p[i]-=z*(k*((2+ell)*u[i]-u[(i+1)%N]-u[(i+N-1)%N])+w*(2.*u[i]-u[(i+5)%N]-u[(i+N-5)%N]));
   for(int i=0;i<N;i++)u[i]+=h*p[i]/(g[j%4]*g[(j+1)%4]);
  }
  Z a=u[N/2+lround(vel*(30-30/c)/h)];
  cout<<setprecision(17)<<a.real()<<" "<<a.imag()<<endl;
 }
}
