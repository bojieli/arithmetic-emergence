#include <vector>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <algorithm>
using namespace std;
const double K=.20890894205034952, tau=2*acos(-1.),eta=1+.04*(.2*log(84.79318771573914)-.8);
const double e[]={1,eta,eta,1};
using V=vector<double>;
void run(int n,int q,int b,int j,double g){
 int N=5*n; double h=.2/n,J=(1+K)*n*n-K,C=12*(1+K)*n*n;
 V a(N),d(N,.2),u(N),v(N),D(N),S(N),f(N),p(N),R(N),F(N),G(N);
 for(int i=0;i<N;i++){
  a[i]=.06*cos(tau*(i-j)/N);
  D[i]=2*K*(1-cos(tau*(q*(i%5)/5.+double(b)/N)))+2*J*(1-cos(tau*b/n));
 }
 auto filter=[&](const V& x,int i){
  return x[i]-(K*(2*x[i]-x[(i+1)%N]-x[(i+N-1)%N])+J*(2*x[i]-x[(i+5)%N]-x[(i+N-5)%N]))/C;
 };
 double peak=0;
 for(int t=0;t<(b?4:8)*n;t++){
  double z=e[t%4],w=e[(t+1)%4];
  for(int i=0;i<N;i++){
   S[i]=z*filter(a,i);double l=1/sqrt(1+S[i]*S[i]);f[i]=l*S[i];p[i]=l*l*l;
  }
  for(int i=0;i<N;i++){
   double A=0,B=0,M=.5*D[i]*z*z*d[i]*d[i],L=D[i]*(2*g*f[i]-1)*z*d[i];
   for(int r:{1,-1,5,-5}){
    int k=(i+N+r)%N;double W=abs(r)==1?K:J;
    double ds=S[i]-S[k],dc=z*(d[i]-d[k]);
    A-=W*z*(a[i]-a[k]); L+=W*(g*(f[i]+f[k])-1)*dc;
    B+=W*(f[i]+f[k])*ds;
    M+=.5*W*(ds*ds+.5*dc*dc);
   }
   R[i]=g*(B+p[i]*M)-pow(S[i],5)/(n*n);F[i]=A;G[i]=L;
  }
  double mean=0;
  for(int i=0;i<N;i++){
   u[i]+=h*z*(F[i]+filter(R,i));v[i]+=h*z*G[i];
   a[i]+=h*u[i]/(z*w);d[i]+=h*v[i]/(z*w);
   peak=max(peak,w*(abs(a[i])+abs(d[i])));mean+=a[i]/N;
  }
  if(t+1==4*n||t+1==8*n)cout<<n<<' '<<q<<' '<<b<<' '<<j<<' '<<g<<' '<<(t+1)/n<<' '<<mean<<' '<<peak<<'\n';
 }
}
int main(){
 cout<<setprecision(17);
 for(int n=1;n<=128;n*=2)for(int q:{0,1,2,-1})for(int b:{0,1})for(int j=0;j<5*n;j++)for(double g:{.032,0.})run(n,q,b,j,g);
}
