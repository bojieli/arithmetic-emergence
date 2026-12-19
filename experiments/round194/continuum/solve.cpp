#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
constexpr int F=11;
using Cell=array<double,F>;
using Cd=complex<double>;
enum {XR,XI,B0,B1,B2,U,YR,YI,Z,J,J0};
double env(double u,double width){
 double r=abs(u)/width;
 if(r>=3)return 0;
 return exp(-.5*r*r)*(r<=2.5?1:.5+.5*cos(2*M_PI*(r-2.5)));
}
int main(int argc,char**argv){
 if(argc!=3)return 1;
 int d=atoi(argv[1]),width=atoi(argv[2]),n=d*160;
 double dx=1./d,dt=dx/2;
 double K=.20890894205034952,eta=1+.04*(-.8+.2*log(84.79318771573914));
 double invHt=.25*(1+2/eta+1/(eta*eta));
 double a2=.5*(1+pow(eta,2))*invHt,a3=.5*(1+pow(eta,3))*invHt,a5=.5*(1+pow(eta,5))*invHt;
 double c2=a2*(1+K),c=sqrt(c2);
 // Reflection reduces the magnetic transverse ground state to three entries.
 double a=1,b=1,lambda=0;
 for(int k=0;k<150;k++){
  double top=6+2*a;
  double u=(1+b+(4+2*cos(2*M_PI/5))*a)/top;
  double v=(a+(5+2*cos(4*M_PI/5))*b)/top;
  a=u;b=v;lambda=K*(8-top);
 }
 double chi[]={1,a,b,b,a},density[5]={};
 for(int x=0;x<5;x++){
  double left=chi[x]-chi[(x+4)%5],right=chi[x]-chi[(x+1)%5];
  density[x]=.25*K*(left*left+right*right+4*(1-cos(2*M_PI*x/5))*chi[x]*chi[x]);
 }
 double m[3]={};
 for(int k=0;k<3;k++)for(int j=0;j<5;j++)m[k]+=.2*density[j]*cos(2*M_PI*j*k/5);
 Cell mass={};
 mass[XR]=mass[XI]=mass[YR]=mass[YI]=a2*lambda;
 for(int k=0;k<3;k++)mass[B0+k]=a2*2*K*(1-cos(2*M_PI*k/5));
 double omega=sqrt(a2*lambda);
 fprintf(stderr,"%.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n",c,omega,lambda,a2,a3,a5,m[0],m[1],m[2]);
 vector<Cell>q(n),p(n);
 int start=80*d,end=200*d,detector=n/2+20*d;
 for(int i=0;i<n;i++)q[i][XR]=.05*env(dx*(i-n/2),12.);
 for(int t=0;t<=end;t++){
  if(t==start)for(int i=0;i<n;i++)q[i][U]=env(dx*(i-n/2)+20,width);
  if(t>=start){
   auto &r=q[detector];
   double time=(t-start)*dt;
   double analytic=.5*(env(40-c*time,width)+env(40+c*time,width));
   printf("%.15g %.17g %.17g %.17g %.17g %.17g\n",time,r[U],r[Z],r[J],r[J0],analytic);
  }
  if(t==end)break;
  for(int i=0;i<n;i++){
   auto &r=q[i];
   double z=r[XR]*r[XR]+r[XI]*r[XI];
   Cell force={};
   force[B0]=force[B1]=force[B2]=a3*z;
   if(t>=start){
    force[YR]=2*a3*lambda*r[U]*r[XR];
    force[YI]=2*a3*lambda*r[U]*r[XI];
    force[Z]=2*a3*m[0]*(r[XR]*r[YR]+r[XI]*r[YI]);
    double avg=m[0]*m[0]*r[B0],all=avg+2*(m[1]*m[1]*r[B1]+m[2]*m[2]*r[B2]);
    force[J]=-3*a5*r[U]*z*all;
    force[J0]=-3*a5*r[U]*z*avg;
   }
   auto &l=q[i==0?n-1:i-1],&ll=q[i<2?i+n-2:i-2];
   auto &right=q[i+1==n?0:i+1],&rr=q[i+2>=n?i+2-n:i+2];
   for(int f=0;f<F;f++){
    double lap=(16*(l[f]+right[f])-ll[f]-rr[f]-30*r[f])/(12*dx*dx);
    double inc=dt*dt*(c2*lap-mass[f]*r[f]+force[f]);
    if(t==0||(t==start&&f>=U))p[i][f]=r[f]+.5*inc-(f==XI?dt*omega*r[XR]:0.);
    else p[i][f]=2*r[f]-p[i][f]+inc;
   }
  }
  q.swap(p);
 }
}
