#include <array>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <vector>
using namespace std;
using Cell=array<double,5>;
int main(int argc,char**argv){
 if(argc!=2)return 1;
 int d=atoi(argv[1]),n=d*180;
 double dx=1./d,dt=dx/2;
 double k=.20890894205034952,lambda=.21591825714206947;
 double e=1+.04*(-.8+.2*log(84.79318771573914)),beta=.25*(1+2/e+1/(e*e));
 double a2=.5*(1+e*e)*beta,a3=.5*(1+e*e*e)*beta,c2=a2*(1+k);
 Cell mass={a2*lambda,a2*lambda,0.,a2*2*k*(1-cos(2*M_PI/5)),a2*2*k*(1-cos(4*M_PI/5))};
 vector<Cell> q(n+1),p(n+1);
 for(int i=0;i<n;i++){
  double r=i*dx/12;
  q[i][0]=r>=3?0.:.05*exp(-.5*r*r)*(r<=2.5?1.:.5+.5*cos(2*M_PI*(r-2.5)));
 }
 for(int tick=0;tick<=240*d;tick++){
  printf("%.15g %.17g %.17g %.17g\n",tick*dt,q[20*d][2],q[20*d][3],q[20*d][4]);
  for(int i=0;i<n;i++){
   double rho=q[i][0]*q[i][0]+q[i][1]*q[i][1];
   for(int j=0;j<5;j++){
    double l=q[i?i-1:1][j],u=q[i][j],r=q[i+1][j];
    double lap=(i?r+l-2*u+(r-l)/i:6*(r-u))/(dx*dx);
    double h=dt*dt*(c2*lap-mass[j]*u+(j>=2?a3*rho:0.));
    p[i][j]=tick==0?u+.5*h-(j==1?dt*sqrt(mass[0])*q[i][0]:0.):2*u-p[i][j]+h;
   }
  }
  q.swap(p);
 }
}
