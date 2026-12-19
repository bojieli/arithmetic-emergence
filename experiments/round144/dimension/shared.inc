#include <array>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <complex>
#include <vector>
#include <cassert>
using namespace std;
using Z=complex<double>;
const Z I(0,1);
const double pi=acos(-1.),dt=.025,e=.125,r=1+.04*(.2*log(84.79318771573914)-.8),
 g[]={1,r,r,1},H=pow((1+1/r)/2,2),k0=.20890894205034952,k=k0*e*e,w=1+k0-k,
 c2=H*(1+k0)*(1+r*r)/2,c=sqrt(c2),mass=sqrt(H*(1+r*r)*.5*k0*(5-sqrt(5.))/2);
double sq(double x){return x*x;}
double disp(double q){return 4*(k*sq(sin(q/2))+w*sq(sin(2.5*q)));}
// canonical p before the first full kick
pair<double,double> map4(double L){
 double a=1,b=0,h=0,d=1;
 for(int j=0;j<4;j++){
  double z=dt*sq(g[j])*L/sq(e),f=dt/(g[j]*g[(j+1)%4]);
  h-=z*a;d-=z*b;a+=f*h;b+=f*d;
 }
 double x=.04*L, S=r+1/r;
 double y=.5*x*(S-x)*((1+r-x)*(1+1/r-x)+2+S-2*x);
 double angle=2*asin(sqrt(y/2));
 double u=sin(300*angle)/sqrt(y*(2-y));
 return {cos(300*angle)+u*(.5*(a-d)+.5*b*dt*L/sq(e)),u*b};
}
double check(double L){
 auto [x,y]=map4(L);Z u(1,0),p(0,1);
 for(int j=0;j<1200;j++){
  p-=dt*sq(g[j%4])*L/sq(e)*u*(j==0?.5:1.);
  u+=dt*p/(g[j%4]*g[(j+1)%4]);
 }
 return abs(u-Z(x,y));
}
const int N=4800;
struct Ax{double L; Z u[2]{},p[2]{};};
int main(){
 double worst=0;
 for(double L:{k*(5-sqrt(5.))/2,.014,.03,.07,1.,5.,11.,12*(1+k0)})worst=max(worst,check(L));
 cerr<<"direct absolute "<<worst<<endl;assert(worst<1e-8);
 vector<Ax> modes;
 double omitted=0;
 for(int j=-N/2;j<N/2;j++){
  double q=2*pi*j/N,filter=pow((1+2*cos(q)+2*cos(2*q))/5,24);
  Ax a{};a.L=disp(q);
  if(filter<1e-18){omitted+=filter*10;continue;}
  for(int m=0;m<2;m++){
   double wave=m*.10,om=hypot(mass,c*wave),vel=c2*wave/om,
      chirp=-om*om*om/(30*c*mass*mass), center=round(vel*(30-30/c)/dt);
   for(int i=-1100;i<1100;i++){
    double Y=dt*i+vel*30/c;
    if(abs(Y)>=18)continue;
    double f=sq(cos(pi*Y/36)),df=-pi/36*sin(pi*Y/18);
    Z base=filter*polar(1.,wave*Y+.5*chirp*Y*Y+q*(center-i))/double(N);
    a.u[m]+=base*f;
    a.p[m]+=(-I*(om+vel*chirp*Y)*f-vel*df)*base/H;
   }
  }
  double size=abs(a.u[0])+abs(a.p[0])+abs(a.u[1])+abs(a.p[1]);
  if(size<1e-18){omitted+=size;continue;}
  modes.push_back(a);
 }
 cerr<<"retained "<<modes.size()<<" omitted l1 "<<omitted<<endl;
 cout<<setprecision(17);
 int n,s,num;
 while(cin>>n>>s>>num){
