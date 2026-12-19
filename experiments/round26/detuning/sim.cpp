#include <cmath>
#include <complex>
#include <iostream>
#include <vector>
#include <iomanip>
#include <random>
using namespace std;
using Z=complex<double>;
constexpr double tau=6.2831853071795864769;
const Z I(0,1);
int main(int argc,char**argv){
 int n=atoi(argv[1]),N=atoi(argv[2]),m=atoi(argv[3]),p=12*n*n,M=p*N;
 double h=atof(argv[4]),eps=atof(argv[5]),noise=atof(argv[6]),dt=atof(argv[7]),T=atof(argv[8]),O=sqrt(1.2);
 mt19937 rng(atoi(argv[9]));
 vector<Z> u(M),v(M);vector<int>l(M),r(M),a(M),b(M);
 double X=1/(h*h),Y=pow(n,4);
 vector<vector<Z>> basis(7,vector<Z>(M));
 for(int j=0;j<N;j++)for(int s=0;s<p;s++){
  int i=j*p+s;
  l[i]=(i+M-p)%M;r[i]=(i+p)%M;a[i]=j*p+(s+p-1)%p;b[i]=j*p+(s+1)%p;
  u[i]=1.;v[i]=-I*O;
  basis[0][i]=1;
  for(int d=1;d<=3;d++){
   int t=d==1?m:d==2?-m:0;
   double D=4*X*pow(sin(tau*t/(2*N)),2)+4*Y*pow(sin(tau*d/(2*p)),2);
   double w=sqrt(D+2.3-sqrt(2.3*2.3+4*O*O*D)),c=.1/(D-w*w+2*O*w-.1);
   Z z=polar(1.,tau*(double(t*j)/N+double(d*s)/p));
   basis[d][i]=z;basis[d+3][i]=conj(z);
   if(d==3)continue;
   u[i]+=eps*(z+c*conj(z));
   v[i]-=eps*I*((O+w)*z+(O-w)*c*conj(z));
  }
  u[i]+=noise*polar(1.,tau*rng()/4294967296.);
 }
 auto verlet=[&](double t){
  for(int i=0;i<M;i++)u[i]+=(t/2)*v[i];
  for(int i=0;i<M;i++){
   Z z=u[i]; double d=norm(z);
   v[i]+=t*(X*(u[l[i]]+u[r[i]]-2.*z)+Y*(u[a[i]]+u[b[i]]-2.*z)+(.1*log(max(1e-300,d))-1.2)*z);
  }
  for(int i=0;i<M;i++)u[i]+=(t/2)*v[i];
 };
 double w=1/(2-cbrt(2.));
 cout<<setprecision(16);
 for(int step=0;step<=llround(T/dt);step++){
  if(step%llround(5/dt)==0){
   double E=0,Q=0,P=0;
   for(int i=0;i<M;i++){
    double d=norm(u[i]);P+=d;Q-=2*imag(conj(u[i])*v[i]);
    E+=norm(v[i])+X*norm(u[r[i]]-u[i])+Y*norm(u[b[i]]-u[i])+(1.3-.1*log(max(1e-300,d)))*d;
   }
   cout<<step*dt<<" "<<E/M<<" "<<Q/M<<" "<<P/M;
   Z modes[7],velocity[7];int id=0;
   for(auto &f:basis){
    Z z=0;for(int i=0;i<M;i++)z+=conj(f[i])*u[i];
    Z dz=0.;for(int i=0;i<M;i++)dz+=conj(f[i])*v[i];
    modes[id]=z/double(M);velocity[id]=dz/double(M);id++;
    cout<<" "<<abs(z)/M;
   }
   auto pairQ=[&](int j){
     double D=4*Y*pow(sin(tau*j/(2*p)),2)+(j==3?0:4*X*pow(sin(tau*m/(2*N)),2));
     Z z=modes[j],y=modes[j+3];
     return norm(velocity[j]+I*O*z)+norm(velocity[j+3]+I*O*y)+D*(norm(z)+norm(y))-.1*norm(z+conj(y)*modes[0]/conj(modes[0]));
   };
   cout<<" "<<pairQ(1)+pairQ(2)<<" "<<pairQ(3)<<"\n";
  }
  verlet(dt*w);verlet(dt*(1-2*w));verlet(dt*w);
 }
}
