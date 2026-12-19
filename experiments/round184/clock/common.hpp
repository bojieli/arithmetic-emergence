#include <iostream>
#include <iomanip>
#include <algorithm>
#include <vector>
#include <cmath>
#include <complex>
using namespace std;
using Z=complex<double>;
const Z I(0,1);
using V=vector<Z>;
const double pi=acos(-1.),dt=.025,e=.125,r=1+.04*(.2*log(84.79318771573914)-.8),
 g[]={1,r,r,1},H=pow((1+1/r)/2,2),k0=.20890894205034952,k=k0*e*e,w=1+k0-k,
 c2=H*(1+k0)*(1+r*r)/2,c=sqrt(c2),mass=sqrt(H*(1+r*r)*.5*k0*(5-sqrt(5.))/2);
double sq(double x){return x*x;}
double disp(double q){return 4*(k*sq(sin(q/2))+w*sq(sin(2.5*q)));}
struct Mat{double u,p;Z phase;double v,d;Z initial_p;};
Mat map4(double L){
 double a=1,b=0,h=0,d=1;
 for(int j=0;j<4;j++){
  double z=dt*sq(g[j])*L/sq(e),f=dt/(g[j]*g[(j+1)%4]);
  h-=z*a;d-=z*b;a+=f*h;b+=f*d;
 }
 double x=.04*L, S=r+1/r;
 double y=.5*x*(S-x)*((1+r-x)*(1+1/r-x)+2+S-2*x);
 double angle=2*asin(sqrt(y/2));
 double u=sin(300*angle)/sqrt(y*(2-y));
 return {cos(300*angle)+u*(.5*(a-d)+.5*b*dt*L/sq(e)),u*b,polar(1.,-300*angle),
         u*(h+(d-a)*.5*dt*L/sq(e)-b*sq(.5*dt*L/sq(e))),
         cos(300*angle)-u*(.5*(a-d)+.5*b*dt*L/sq(e)),
         (polar(1.,-angle)-a)/b-.5*dt*L/sq(e)};
}
int N,L,M,radius=160;
double q(int i){return 2*pi*(i-M)/L;}
struct Basis{Z r,p,ref,phase;};
struct Obs{double fraction;Z center;};
Obs measure(const V &a,int step,int zstep,int origin=0,V* store=nullptr){
 int u=radius/step,z=radius/zstep, B=2*u+1,D=2*z+1;
 V xf(B*N),zf(D*N);
 for(int i=0;i<N;i++){
  for(int l=0;l<B;l++)xf[i*B+l]=polar(1.,(l-u)*step*dt*q(i));
  for(int l=0;l<D;l++)zf[i*D+l]=polar(1.,((l-z)*zstep+origin)*dt*q(i));
 }
 V tmp(B*N*N),mid(B*B*N);
 double total=0,in=0;
 for(int i=0;i<N;i++)for(int j=0;j<N*N;j++){
  Z b=a[N*N*i+j];total+=norm(b);
  for(int l=0;l<B;l++)tmp[j*B+l]+=b*xf[i*B+l];
 }
 for(int i=0;i<N;i++)for(int j=0;j<N*B;j++){
  Z b=tmp[N*B*i+j];
  for(int l=0;l<B;l++)mid[j*B+l]+=b*xf[i*B+l];
 }
 Z center{};
 for(int x=-u;x<=u;x++)for(int y=-u;y<=u;y++){
  int t=radius*radius-step*step*(x*x+y*y);
  if(t<0)continue;
  int m=int(sqrt(t))/zstep;
  V h(2*m+1);
  for(int j=0;j<N;j++){
   Z b=mid[(j*B+x+u)*B+y+u];
   for(int l=-m;l<=m;l++)h[l+m]+=b*zf[j*D+l+z];
  }
  for(auto b:h){in+=norm(b);if(store)store->push_back(b);}
  if(x==0&&y==0)center=h[m];
 }
 return {in*sq(step*dt/L)*(zstep*dt/L)/total,center};
}
double predict(double wave,double s,double mu,double alpha){
 double v=c2*wave/hypot(mass,c*wave),base=v-c2*wave/hypot(mu,c*wave),x=0,z=0;
 for(int i=0;i<N;i++){
  double p=q(i),a=exp(-.5*sq((p-wave)/s));
  x+=a*(base+c2*p/hypot(mu,c*p));z+=a;
 }
 return -30*x/z;
}
