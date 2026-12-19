#include <algorithm>
#include <array>
#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Source=array<double,5>;
using Wave=array<double,4>;
double env(double x,double width){
 double r=abs(x)/width;
 return r>=3?0.:exp(-.5*r*r)*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
}
using Profile=array<double,3>;
constexpr int nk=8;
double freq[nk]={0,.5,1,2,4,8,16,32};
array<Profile,nk> profile(double x){
 array<Profile,nk> out={};
 double r=abs(x);
 if(r>=9.)return out;
 double a=exp(-x*x/18.),d=-x*a/9.,e=a*(x*x/81.-1./9.);
 if(r>7.5){
  double h=M_PI/1.5;
  double w=.5+.5*cos(h*(r-7.5)),w1=-.5*h*sin(h*(r-7.5))*(x>0?1.:-1.),w2=-.5*h*h*cos(h*(r-7.5));
  e=e*w+2*d*w1+a*w2;d=d*w+a*w1;a*=w;
 }
 double sn=0,cs=1;
 for(int i=0;i<nk;i++){
  if(i==1){sn=sin(x*.5);cs=cos(x*.5);}
  if(i>1){double y=cs*cs-sn*sn;sn*=2*cs;cs=y;}
  double k=freq[i];
  out[i]={a*cs,d*cs-k*a*sn,(e-k*k*a)*cs-2*k*d*sn};
 }
 return out;
}
vector<array<double,2>> gauss(int n){
 vector<array<double,2>> points;
 for(int k=1;k<=n;k++){
  double x=cos(M_PI*(k-.25)/(n+.5)),dp=0;
  for(int j=0;j<9;j++){
   double p0=1,p1=x;
   for(int i=2;i<=n;i++){double v=((2*i-1)*x*p1-(i-1)*p0)/i;p0=p1;p1=v;}
   dp=n*(x*p1-p0)/(x*x-1);
   double delta=p1/dp;
   x-=delta;if(abs(delta)<1.e-15)break;
  }
  points.push_back({x,2./((1-x*x)*dp*dp)});
 }
 return points;
}

int main(int argc,char**argv){
 if(argc!=4)return 1;
 double dx=atof(argv[1]),dt=.5*dx;
 int edge=round(atof(argv[2])/dx),R=round(180./dx),W=2*edge+1,sz=(edge+1)*W;
 int start=round(40/dt),stop=round(88/dt);
 double Amp=atof(argv[3]);
 // R194 coefficients from the transverse cell
 double c=1.0995090485081085,K=.20890894205034952,lambda=.21591825714206947,omega=.4646722054806382;
 double a2=1.0000092692679048,a3=1.0017763368134887,a5=1.0053291631808401;
 double m0=.032460250980864684,m1=.007978924408551311,m2=-.010261378095868384;
 Source mass={omega*omega,omega*omega,0.,a2*2*K*(1-cos(2*M_PI/5)),a2*2*K*(1-cos(4*M_PI/5))};
 vector<Source> x(R+2),xp(R+2);
 vector<Wave> table(R+2);
 for(int i=0;i<=R;i++)x[i][0]=Amp*env(i*dx,12.);
 int lo=int(floor((40/c-5)/dt))-2,hi=int(ceil((40/c+5)/dt))+2;
 auto nodes=gauss(atoi(argv[2]));
 vector<array<double,2*nk>>responses(hi+1);
 vector<double>ray(hi+1),density(hi+1);
 for(int tick=0;tick<=stop;tick++){
  for(int j=0;j<R;j++){
   double density=x[j][0]*x[j][0]+x[j][1]*x[j][1];
   for(int k=0;k<5;k++){
    double l=x[j?j-1:1][k],u=x[j][k],r=x[j+1][k];
    double lap=(j?l-2*u+r+(r-l)/j:6*(r-u))/(dx*dx);
    double inc=dt*dt*(c*c*lap-mass[k]*u+(k>=2?a3*density:0.));
    xp[j][k]=tick==0?u+.5*inc-(k==1?omega*dt*x[j][0]:0.):2*u-xp[j][k]+inc;
   }
  }
  if(tick<start){x.swap(xp);continue;}
  double s=(tick-start)*dt;
  for(int j=0;j<R;j++){
   double l=x[j?j-1:1][2],q=x[j][2],r=x[j+1][2],dens=x[j][0]*x[j][0]+x[j][1]*x[j][1];
   double weighted=m0*m0*q+2*(m1*m1*x[j][3]+m2*m2*x[j][4]);
   table[j]={m0*q,m0*(r-l)/(2*dx),m0*(j?l-2*q+r+(r-l)/j:6*(r-q))/(dx*dx),-3*a5*dens*weighted};
  }
  for(int it=max(tick-start,lo);it<=hi;it++){
   double t=it*dt,rad=c*(t-s),q0=abs(20-rad)/dx;
   int j0=int(q0);
   ray[it]+=dt*((s==0||tick-start==it)?.5:1.)*(table[j0][0]*(1-(q0-j0))+table[j0+1][0]*(q0-j0));
   density[it]-=dt*((s==0||tick-start==it)?.5:1.)*(table[j0][3]*(1-(q0-j0))+table[j0+1][3]*(q0-j0));
   if(tick-start==it)continue;
   for(int sign:{-1,1}){
    double low=max(-9.,40+sign*c*s-rad),high=min(9.,40+sign*c*s+rad);
    if(high<=low)continue;
    for(int i=-6;i<6;i++){
     double l=max(low,1.5*i),r=min(high,1.5*(i+1));
     if(r<=l)continue;
     double half=.5*(r-l),mid=.5*(r+l);
     for(auto point:nodes){
      double xi=mid+half*point[0],w=xi-20-sign*c*s;
      double radius=sqrt(max(0.,40*w-400+rad*rad));
      double y=radius/dx;
      int j=int(y);double a=y-j;
      Wave val;
      for(int k=0;k<4;k++)val[k]=(1-a)*table[j][k]+a*table[j+1][k];
      double wt=dt*(s==0?.5:1.)*half*point[1]/(4*c);
      double g1=-8*.04*a3*wt;
      double ratio=radius>0?w/radius:0.;
      auto u=profile(xi);
      for(int k=0;k<nk;k++){
       responses[it][2*k]+=g1*(val[0]*u[k][2]+val[2]*u[k][0]+val[1]*ratio*u[k][1]);
       responses[it][2*k+1]+=wt*val[3]*u[k][0];
      }
     }
    }
   }
  }
  x.swap(xp);
 }
 for(int it=lo;it<=hi;it++){
  double t=dt*it;
  printf("%.14g %.17g",t,4*.04*a3*ray[it]/(c*c));
  printf(" %.17g",density[it]/(2*c*c));
  auto u=profile(40-c*t);
  for(int k=0;k<nk;k++)printf(" %.17g %.17g %.17g %.17g",.5*u[k][0],-.5*c*u[k][1],responses[it][2*k],responses[it][2*k+1]);
  putchar('\n');
 }
}
