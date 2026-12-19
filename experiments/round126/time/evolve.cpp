#include <array>
#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
using F=array<double,5>;
constexpr double K=.20890894205034952,C=12*(1+K),tau=.04,G=.001;
const double eta=1+tau*(.2*log(84.79318771573914)-.8),lo=2/(1+eta),hi=eta*lo,g[4]={lo,hi,hi,lo};
double diff5(double a,double x){return x*(x*(x*(x*(x+5*a)+10*a*a)+10*a*a*a)+5*a*a*a*a);}
int main(){
 int d,charged,beta;
 double m,delta;
 const double t=2*acos(-1.)/5,c=cos(t);
 F magnetic;
 for(int x=0;x<5;x++)magnetic[x]=2*(1-cos(2*t*x));
 while(scanf("%d %d %d %lf %lf",&d,&charged,&beta,&m,&delta)==5){
  const double ep=1./d,k=K*ep*ep,amp=delta*ep;
  F shape{},r{},z{},R{},Z{},f{},v{},s{},B{},J{},Jv{},acc{},lap{};
  double norm=0,peak=0;
  for(int x=0;x<5;x++){
   shape[x]=charged?(x?c:1):cos(t*x);
   norm+=shape[x]*shape[x];
   (charged?z:r)[x]=amp*shape[x]/lo;
  }
  array<double,251>record{};
  for(int n=0;n<=1000*d;n++){
   double a=g[n%4],an=g[(n+1)%4],bg=a*m,proj=0;
   for(int x=0;x<5;x++){
    f[x]=a*r[x];v[x]=a*z[x];
    peak=max(peak,abs(bg+f[x])+abs(v[x]));
    proj+=shape[x]*(charged?v[x]:f[x]);
   }
   if(n%(4*d)==0)record[n/(4*d)]=proj/norm;
   if(n==1000*d)break;
   for(int x=0;x<5;x++){
    lap[x]=k*(2*f[x]-f[(x+1)%5]-f[(x+4)%5]);
    s[x]=f[x]-lap[x]/C;
    double u=bg+s[x];B[x]=u/sqrt(ep*ep+u*u);
   }
   for(int x=0;x<5;x++){
    double mass=.5*magnetic[x]*v[x]*v[x],flux=0,vc=(2*G*B[x]-1)*magnetic[x]*v[x];
    for(int y:{(x+1)%5,(x+4)%5}){
     double ds=s[x]-s[y],dv=v[x]-v[y],pair=B[x]+B[y];
     mass+=.5*(ds*ds+.5*dv*dv);
     flux+=pair*ds;
     vc+=(G*pair-1)*dv;
    }
    double w=ep*ep+(bg+s[x])*(bg+s[x]);
    J[x]=G*k*(flux+ep*ep*mass/(w*sqrt(w)))-beta*diff5(bg,s[x]);
    Jv[x]=k*vc;
   }
   for(int x=0;x<5;x++){
    double Tj=J[x]-k/C*(2*J[x]-J[(x+1)%5]-J[(x+4)%5]);
    R[x]+=a*tau*(Tj-lap[x]);Z[x]+=a*tau*Jv[x];
    r[x]+=R[x]/(a*an);z[x]+=Z[x]/(a*an);
   }
  }
  if(peak>=1)return 1;
  printf("%.17g",peak);for(double val:record)printf(" %.17g",val);puts("");
 }
}
