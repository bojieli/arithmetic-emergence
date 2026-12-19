#include <cmath>
#include <complex>
#include <vector>
#include <array>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Z=complex<double>;
template<int N> void run(double mix,int both,int div,double dt,double h){
 constexpr int K=N/2,L=1601;
 using Row=array<Z,K+1>;
 vector<Row>a(L),b(L);
 double m2=(2-2*cos(2*M_PI/5))/8,lam[N]={};
 for(int j=1;j<N;j++)lam[j]=m2*((1-mix)*pow(sin(M_PI*j/N)/sin(M_PI/N),2)+mix*pow(sin(2*M_PI*j/N)/sin(2*M_PI/N),2));
 for(int i=1;i<L;i++)for(int j=1;j<=K;j++)if(j==1||both==j){
  a[i][j]=.009208151015845567/div*.5*i*exp(-.5*h*h*i*i/4900.);
  b[i][j]=Z(0,-sqrt(lam[j]))*a[i][j];
 }
 long double init=0,sum=0,peak=0,err=0;
 for(int t=0;t<=lround(100/dt);t++){
  long double J=0,T=0;
  for(int i=1;i<L-2;i++){
   Z x[N],c[N]={},g[N]={};
   x[0]=1.+a[i][0]/double(i);
   for(int j=1;j<=K;j++){x[j]=a[i][j]/double(i);x[N-j]=conj(x[j]);}
   // Unwrapped nonnegative sums, including negative signed pairs of indices.
   for(int j=0;j<N;j++)for(int k=max(-K,j-K);k<=K;k++)
    c[j]+=x[(k+N)%N]*x[(j-k+N)%N];
   double torque=0;
   for(int j=1;j<=K;j++){
    torque+=lam[j]*imag(c[j]*c[N-j]);
    g[j]=lam[j]*(c[j]+conj(c[N-j]));g[N-j]=conj(g[j]);
   }
   T-=N*.25*i*i*torque;
   for(int j=0;j<=K;j++){
    Z f=0;
    for(int k=1;k<N;k++)f+=g[k]*x[(j+N-k)%N];
    Z u=a[i][j],lap=(16.*(a[i-1][j]+a[i+1][j])-30.*u-a[i+2][j]-(i==1?-u:a[i-2][j]))/(12.*h*h);
    Z acc=lap-.5*i*f;
    Z next=t?2.*u-b[i][j]+dt*dt*acc:u+dt*(b[i][j]+.5*dt*acc);
    if(j==0)next=real(next);
    b[i][j]=next;
    J-=j*imag(conj(u)*next)/dt;
   }
  }
  if(!t)init=J;else sum+=dt*T;
  peak=max(peak,abs(sum/init));err=max(err,abs((J-init-sum)/init));
  a.swap(b);
 }
 printf("%d %.2f %d %d %.3f %.15Le %.6Le\n",N,mix,both,div,dt,peak,err);
}
int main(int argc,char**argv){
#define TEST(n) case n:run<n>(atof(argv[2]),atoi(argv[3]),atoi(argv[4]),atof(argv[5]),atof(argv[6]));break
 switch(atoi(argv[1])){TEST(5);TEST(7);TEST(9);TEST(11);TEST(13);TEST(15);TEST(17);TEST(19);}
}
