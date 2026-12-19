#include <array>
#include <complex>
#include <algorithm>
#include <vector>
#include <cstdio>
#include <cmath>
#include <cstdlib>
using namespace std;
using Z=complex<double>;
using Field=array<Z,5>;
using Profile=array<double,5>;
constexpr int NG=5,N=4+NG;
const double gammas[NG]={.016,.032,.064,.128,.256};
using State=array<array<Field,N>,2>;
double K=.20890894205034952;
double eta=1+.04*(-.8+.2*log(84.79318771573914)),inv=.25*(1+2/eta+1/(eta*eta));
double a2=.5*(1+eta*eta)*inv,a3=.5*(1+pow(eta,3))*inv,a5=.5*(1+pow(eta,5))*inv;
struct Clock{
 Profile chi,diag,m;double omega,norm;
 Clock(int r){
  chi.fill(1.);
  for(int i=0;i<5;i++)diag[i]=cos(2*M_PI*i*r/5.);
  for(int k=0;k<300;k++){
   Profile q;
   for(int i=0;i<5;i++)q[i]=chi[(i+4)%5]+chi[(i+1)%5]+(4+2*diag[i])*chi[i];
   for(int i=0;i<5;i++)chi[i]=q[i]/q[0];
   omega=sqrt(a2*K*(8-q[0]));
  }
  norm=0.;
  for(int i=0;i<5;i++){
   double x=chi[i],l=chi[(i+4)%5],r=chi[(i+1)%5];
   norm+=x*x;m[i]=K*.25*((x-l)*(x-l)+(x-r)*(x-r)+4*(1-diag[i])*x*x);
  }
 }
 Z proj(const Field&q)const{
  Z y=0;
  for(int i=0;i<5;i++)y+=chi[i]*q[i];
  return y/norm;
 }
 void drive(Field&f,const Field&q,const Profile&s)const{
  for(int i=0;i<5;i++){
   int l=(i+4)%5,r=(i+1)%5;
   f[i]+=K*((s[i]+s[l])*(q[i]-q[l])+(s[i]+s[r])*(q[i]-q[r])+4*s[i]*(1-diag[i])*q[i]);
  }
 }
 State rhs(const State&u,double t,const Profile&s)const{
  State v;v[0]=u[1];
  for(int k=0;k<N;k++)for(int i=0;i<5;i++){
   const auto&q=u[0][k];
   v[1][k][i]=-a2*K*((4-2*diag[i])*q[i]-q[(i+4)%5]-q[(i+1)%5]);
  }
  Z phase=polar(1.,-omega*t),z=proj(u[0][0]);
  Field free,parallel,orth;Profile s1,s3;
  for(int i=0;i<5;i++){
   free[i]=phase*chi[i];parallel[i]=z*chi[i];orth[i]=u[0][0][i]-parallel[i];
   s1[i]=a3*s[i];s3[i]=-.5*a5*s[i]*s[i]*s[i];
  }
  drive(v[1][0],free,s1);drive(v[1][1],parallel,s1);drive(v[1][2],orth,s1);drive(v[1][3],free,s3);
  for(int k=4;k<N;k++){
   double p=gammas[k-4]*gammas[k-4];Field q;Profile w,diff;
   for(int i=0;i<5;i++){
    q[i]=u[0][0][i]+p*u[0][k][i];
    double m=p*s[i]*s[i];
    double a=sqrt(1+m),b=sqrt(1+eta*eta*m);
    diff[i]=-.5*inv*pow(s[i],3)*(1/(a*(a+1))+pow(eta,5)/(b*(b+1)));
    w[i]=.5*inv*s[i]*(1./sqrt(1+m)+eta*eta*eta/sqrt(1+eta*eta*m));
   }
   drive(v[1][k],q,w);drive(v[1][k],free,diff);
  }
  return v;
 }
 void write(const State&u,double t)const{
  Z factor=.5*polar(1.,omega*t);
  for(int k=0;k<N;k++){
   Z z=factor*(proj(u[0][k])+Z(0,1./omega)*proj(u[1][k]));
   printf(" %.17g %.17g",z.real(),z.imag());
  }
 }
};
State add(const State&a,const State&b,double h){
 State x;
 for(int k=0;k<2;k++)for(int j=0;j<N;j++)for(int i=0;i<5;i++)x[k][j][i]=a[k][j][i]+h*b[k][j][i];
 return x;
}
int main(int argc,char**argv){
 if(argc!=2)return 1;
 int d=atoi(argv[1]);double dt=.5/d;
 Clock one(1);
 double m[3]={};
 for(int j=0;j<3;j++)for(int i=0;i<5;i++)m[j]+=.2*one.m[i]*cos(2*M_PI*j*i/5);
 vector<Profile> raw;
 double time,b0,b1,b2;
 while(scanf("%lf%lf%lf%lf",&time,&b0,&b1,&b2)==4){
  Profile a;
  for(int i=0;i<5;i++)a[i]=m[0]*b0+2*(m[1]*b1*cos(2*M_PI*i/5)+m[2]*b2*cos(4*M_PI*i/5));
  raw.push_back(a);
 }
 if(raw.size()!=240*d+1)return 2;
 double T=40/sqrt(a2*(1+K)),ends[3]={40.,40.+T,40.+2*T};
 for(int mode=0;mode<4;mode++)for(int r=1;r<=2;r++)for(int ell=0;ell<(mode==3?5:1);ell++){
  Clock c(r);State u={};int z=0;
  auto field=[&](int tick,int i){
   if(mode==0)return 0.;
   if(mode==1)return .003;
   if(mode==3)return raw[tick][(i+ell)%5];
   double a=0;for(double x:raw[tick])a+=.2*x;return a;
  };
  for(int i=0;i+1<int(raw.size())&&z<3;i++){
   double t=i*dt;
   while(t<(i+1)*dt&&z<3){
    double stop=min(t+dt/SUB,min((i+1)*dt,ends[z])),h=stop-t;
    auto at=[&](double time){
     Profile s;double w=(time-i*dt)/dt;
     for(int j=0;j<5;j++)s[j]=(1-w)*field(i,j)+w*field(i+1,j);
     return s;
    };
    Profile mid=at(t+h*.5);
    State k1=c.rhs(u,t,at(t)),k2=c.rhs(add(u,k1,h*.5),t+.5*h,mid),k3=c.rhs(add(u,k2,h*.5),t+.5*h,mid),k4=c.rhs(add(u,k3,h),stop,at(stop));
    u=add(add(add(add(u,k1,h/6),k2,h/3),k3,h/3),k4,h/6);
    t=stop;
    if(t==ends[z]){printf("%d %d %d %d %.17g",mode,r,ell,z,c.omega);c.write(u,t);putchar('\n');z++;}
   }
  }
 }
}
