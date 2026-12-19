#include <cmath>
#include <vector>
#include <array>
#include <complex>
#include <cstdio>
#include <cstdlib>
using namespace std;
using V=array<double,5>;
const double B=.95,mu=.9045084971874737,m=sqrt(mu),k=.5915727113446468,S=sqrt(3.);
constexpr int fwd(int j){return j==4?0:j+1;}
constexpr int back(int j){return j?j-1:4;}
struct Cell{V u,v,y,p,flux,force,F;double sn,cs,sc,ss;};
int main(int argc,char** argv){
 int N=atoi(argv[1]),ref=atoi(argv[2]); double r=atof(argv[3]),A=atof(argv[4]),h=2*M_PI/N,om=2*sqrt(3*B)*sin(h/2),amp=.5*2*sin(h/2)/h;
 bool lin=A==0;if(lin)A=.001;
 double D2=12*pow(sin(k/2),2),tr=r*r+(B+mu*amp*amp)*D2,w=sqrt(.5*(tr+sqrt(tr*tr-4*B*D2*r*r)));
 complex<double> ratio=S*amp*m*r*(polar(1.,k)-1.)/(w*w-r*r);
 int n=ceil(ref/(.1*h));double dt=1/(h*n),start=0,e0=0;
 vector<Cell> grid(N);V basis,Db;
 for(int a=0;a<5;a++)basis[a]=cos(4*M_PI*a/5);
 for(int a=0;a<5;a++)Db[a]=(basis[fwd(a)]-basis[a])/(2*m);
 for(int j=0;j<N;j++){
  auto& c=grid[j];double l=j-N/3,theta=h*l;
  c.sn=sin(theta);c.cs=cos(theta);c.sc=amp*cos(theta+h/2);c.ss=amp*sin(theta+h/2);
  double q=l/10.,window=abs(q)<3?exp(-q*q/2)*pow(cos(M_PI*q/6),2):0;
  auto f=polar(A*window,k*l);
  for(int a=0;a<5;a++){
   c.u[a]=basis[a]*f.real();c.v[a]=w*basis[a]*f.imag();c.y[a]=Db[a]*(ratio*f).real();c.p[a]=w*Db[a]*(ratio*f).imag();
  }
 }
 for(int i=0;i<=n;i++){
  double C=cos(om*i*dt),T=sin(om*i*dt),d=dt*((i==0||i==n)?.5:1.);
  double beyond=0,field=0;double energy=0,x=0,gvel=0,xg=0,tail=0;
  for(int j=0;j<N;j++){
   auto& c=grid[j];auto& right=grid[j==N-1?0:j+1];
   double s=C*c.sc+T*c.ss,X=1.5+.5*(C*c.sn-T*c.cs);
   V g,Q,U;
   for(int a=0;a<5;a++){
    g[a]=right.u[a]-c.u[a];
    Q[a]=g[a]*(s+(lin?0:.5*g[a]));
    U[a]=c.u[a]*(X+(lin?0:.5*h*c.u[a]));
   }
   for(int a=0;a<5;a++)c.F[a]=r*c.y[a]+S*.5*(Q[fwd(a)]-Q[a]);
   for(int a=0;a<5;a++){
    c.flux[a]=3*B*g[a]+S*(s+(lin?0:g[a]))*.5*(c.F[back(a)]-c.F[a]);
    c.force[a]=-h*h*(X+(lin?0:h*c.u[a]))*.25*(2*U[a]-U[back(a)]-U[fwd(a)]);
   }
  }
  if(!i||i==n)for(int j=0;j<N;j++){
   auto& c=grid[j]; auto& left=grid[j?j-1:N-1];auto& right=grid[j==N-1?0:j+1];
   double X=1.5+.5*(C*c.sn-T*c.cs);
   V U,g;
   for(int a=0;a<5;a++){
    g[a]=right.u[a]-c.u[a];U[a]=c.u[a]*(X+(lin?0:.5*h*c.u[a]));
   }
   for(int a=0;a<5;a++){
    if(i==n){c.p[a]-=d*r*c.F[a];c.v[a]+=d*(c.flux[a]-left.flux[a]+c.force[a]);}
    if(!i||i==n){
     double pos=(j-N/3)*h/S,gu=.5*h*(U[fwd(a)]-U[a]),v=c.v[a],p=c.p[a],b=c.F[a];
     double E=v*v+3*B*g[a]*g[a],Et=E+p*p+b*b+gu*gu;
     if(fabs(pos)>sqrt(B)+.005+31*h/S){beyond+=Et;field+=E;}
     energy+=Et;x+=Et*pos;gvel+=E;xg+=E*pos;
     if(j<N/40||j>N-N/40)tail+=Et;
    }
   }
  }
  if(!i){start=x/energy;e0=energy;}
  if(i==n){printf("%d %d %.3g %.3g %.10g %.10g %.10g %.6g %.12g %.12g\n",N,ref,r,lin?0:A,x/energy-start,energy/e0,xg/gvel,tail/energy,beyond/energy,field/gvel);return !isfinite(energy);}
  for(int j=0;j<N;j++){
   auto& c=grid[j];auto& left=grid[j?j-1:N-1];
   for(int a=0;a<5;a++){
    c.v[a]+=d*(c.flux[a]-left.flux[a]+c.force[a]);
    c.p[a]-=d*r*c.F[a];
    c.u[a]+=dt*c.v[a];c.y[a]+=dt*c.p[a];
   }
  }
 }
}
