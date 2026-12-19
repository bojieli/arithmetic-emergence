#include <array>
#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std;
using Field=array<double,5>;
constexpr double K=.20890894205034952,lambda=.21591825714206947,omega=.4646722054806382;
constexpr double a2=1.0000092692679048,a3=1.0017763368134887,a5=1.0053291631808401;
constexpr double m0=.032460250980864684,m1=.007978924408551311,m2=-.010261378095868384;
constexpr double c2=a2*(1+K),g=.032;
const double c=sqrt(c2);
double env(double x,double width){
 double r=abs(x)/width;
 return r>=3?0.:exp(-.5*r*r)*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
}
double sq(double x){return x*x;}
struct Source{
 double dx,dt;int R;
 vector<Field> q,p;
 vector<double> grad,lap;
 Field mass={omega*omega,omega*omega,0.,a2*2*K*(1-cos(2*M_PI/5)),a2*2*K*(1-cos(4*M_PI/5))};
 Source(double h,double step):dx(h),dt(step),R(round(180./dx)),q(R+1),p(R+1),grad(R+1),lap(R+1){
  for(int i=0;i<R;i++)q[i][0]=.05*env(i*dx,12.);
 }
 void prepare(int tick){
  for(int i=0;i<R;i++){
   double density=sq(q[i][0])+sq(q[i][1]);
   for(int k=0;k<5;k++){
    double u=q[i][k],l=q[i?i-1:1][k],r=q[i+1][k];
    double L=(i?l-2*u+r+(r-l)/i:6*(r-u))/(dx*dx);
    double inc=dt*dt*(c2*L-mass[k]*u+(k>=2?a3*density:0.));
    p[i][k]=tick==0?u+.5*inc-(k==1?omega*dt*q[i][0]:0.):2*u-p[i][k]+inc;
    if(k==2){grad[i]=(r-l)/(2*dx);lap[i]=L;}
   }
  }
 }
 void update(){p.swap(q);}
};
