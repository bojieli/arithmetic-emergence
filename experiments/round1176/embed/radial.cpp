#include <vector>
#include <cmath>
#include <cstdio>
#include <complex>
#include <algorithm>
using namespace std;
using Z=complex<double>;
constexpr int L=801,N=125;
double dt=.05;
int id(int x,int y,int z){return (x+5)%5*25+(y+5)%5*5+(z+10)%5;}
vector<double> base((2001)*5*L);
void go(int div,int both,double eps,int mod){
 vector<double>a(N*L),b(N*L),w(N*L),P(5*L),Q(5*L);
 Z phases[2][5];int idx[N][4];double speed[N];
 double A=.009208151015845567/div,ang=2*M_PI/5;
 auto m=[&](int k){return sqrt((2-2*cos(k*ang))/8);};
 for(int k=0;k<2;k++)for(int x=0;x<5;x++)phases[k][x]=polar(.2,-(k+1)*ang*x);
 for(int j=0;j<N;j++){
   int x=j/25,y=j/5%5,z=j%5;
   idx[j][0]=id(x+1,y,z);idx[j][1]=id(x-1,y,z);idx[j][2]=id(x,y+1,z+x);idx[j][3]=id(x,y-1,z-x);
   speed[j]=1+.1*(mod==0?0:cos((mod==1?x:z)*ang));
   for(int i=1;i<L;i++){
     double r=A*i*exp(-.5*i*i/4900.);
     a[j*L+i]=r*(cos(x*ang)+both*cos(2*x*ang)+eps*cos(z*ang));
     b[j*L+i]=r*(m(1)*sin(x*ang)+both*m(2)*sin(2*x*ang)+eps*m(1)*sin(z*ang));
   }
 }
 double init=0,peak=0,perp=0,diff=0,norm=0;
 bool maincase=div==1&&both==0&&eps==0&&mod==0;
 auto project=[](vector<double>&y,vector<double>&p){
   fill(p.begin(),p.end(),0.);
   for(int j=0;j<N;j++)for(int i=1;i<L-2;i++)p[(j/25)*L+i]+=y[j*L+i];
   for(double&v:p)v*=.04;
 };
 project(a,P);
 for(double v:P)norm+=v*v;
 for(int t=0;t<=2000;t++){
   for(int j=0;j<N;j++)for(int i=1;i<L;i++){
     int k=j*L+i;w[k]=a[k]*(2+a[k]/i);
   }
   for(int j=0;j<N;j++){
     auto u=&a[j*L];auto y=&b[j*L];
     auto d=&w[j*L];auto s=&w[idx[j][0]*L]; auto h=&w[idx[j][1]*L];auto f=&w[idx[j][2]*L];auto g=&w[idx[j][3]*L];
     for(int i=1;i<L-2;i++){
        double lap=(16*(u[i-1]+u[i+1])-30*u[i]-u[i+2]-(i==1?-u[1]:u[i-2]))/12;
        double grad=(1+u[i]/i)*(4*d[i]-s[i]-h[i]-f[i]-g[i])/16;
        double acc=lap*speed[j]-grad;
        y[i]=t?2*u[i]-y[i]+dt*dt*acc:u[i]+dt*(y[i]+.5*dt*acc);
     }
   }
   project(b,Q);
   double J=0;
   for(int i=1;i<L-2;i++)for(int k=0;k<2;k++){
      Z p=0,q=0;
      for(int x=0;x<5;x++){p+=phases[k][x]*P[L*x+i];q+=phases[k][x]*Q[L*x+i];}
      J-=(k+1)*imag(conj(p)*q)/dt;
   }
   if(!t)init=J;
   peak=max(peak,abs(J/init-1));
   if(t%10==0){
     double res=0,delta=0;
     for(int j=0;j<N;j++)for(int i=1;i<L-2;i++)res+=pow(a[j*L+i]-P[j/25*L+i],2);
     for(int i=0;i<L*5;i++){
       if(maincase)base[t*5*L+i]=P[i];
       delta+=pow(base[t*5*L+i]-P[i],2);
     }
     perp=max(perp,sqrt(res/(25*norm)));diff=max(diff,sqrt(delta/norm));
   }
   a.swap(b);P.swap(Q);
 }
 printf("%d %d %.6g %d %.14g %.12g %.12g\n",div,both,eps,mod,peak,perp,(div==1&&!both)?diff:0.);fflush(stdout);
}
int main(){
  printf("div both perturb coefficient peak outside change\n");
  for(int both:{0,1})for(int d:{1,2})go(d,both,0,0);
  for(double eps:{.001,.01,.1})go(1,0,eps,0);
  for(int j:{1,2})go(1,0,0,j);
}
