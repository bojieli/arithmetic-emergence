#include <array>
#include <complex>
#include <cstdio>
#include <cmath>
#include <algorithm>
using namespace std;
using Z=complex<double>;
constexpr int M=10,N=M*M*M;
using R=array<double,N>;
using F=array<Z,N>;
constexpr double K=.20890894205034952,C=12*(1+K),h2=.04,U=84.79318771573914,V=35.209983648649875;
const double delta=2*acos(-1.)/5;
int idx(int x,int y,int w){return (x%10)*100+(y%10)*10+w%10;}
struct Edge{int i,j;Z t;double k;};
int main(){
 int a,b,q,d;double gamma,alpha,beta;
 while(scanf("%d%d%d%d%lf%lf%lf",&a,&b,&q,&d,&gamma,&alpha,&beta)==7){
  double ep=1./d,k=K*ep*ep,H=1+K-k;
  R u{},p{},s{},g{},bprime{},A{},m{},lb{},Lu{},La{};
  F psi{},prev{},acc{};
  array<Edge,6*N>E;
  int h=0;
  for(int x=0;x<M;x++)for(int y=0;y<M;y++)for(int w=0;w<M;w++){
   int i=idx(x,y,w);
   for(int r:{1,5}){
    double c=r==1?k:H;
    E[h++]={i,idx(x+r,y,w),1.,c};
    int phase=(q*r*x%5+5)%5;
    E[h++]={i,idx(x,y+r,w),polar(1.,delta*phase),c};
    E[h++]={i,idx(x,y,w+r),1.,c};
   }
   if(x%5==a&&y%5==0)psi[i]+=polar(.1*ep,alpha);
   if(y%5==b)psi[i]+=polar(.1*ep,beta+delta*(w%5));
  }
  prev=psi;double peak=0,cover=0;
  auto lap=[&](const R&f,R&out){
   out.fill(0);
   for(auto&e:E){double t=e.k*(f[e.i]-f[e.j]);out[e.i]+=t;out[e.j]-=t;}
  };
  for(int t=0;t<=8*d;t++){
   for(int i=0;i<N;i++)peak=max(peak,abs(u[i])+abs(psi[i]));
   if(t==1||t==2||t==d||t==4*d||t==8*d){
    Z sum=0;Z local[25]={};
    for(int x=0;x<M;x++)for(int y=0;y<M;y++)for(int w=0;w<M;w++){
     int i=idx(x,y,w),j=idx(x%5,y%5,w%5);
     cover=max(cover,max(abs(u[i]-u[j]),abs(psi[i]-psi[j])));
     Z z=u[i]*polar(2./(ep*N),-delta*(w%5));
     sum+=z;local[5*(x%5)+y%5]+=25.*z;
    }
    printf("%d %.17g %.17g %.17g %.17g",t,peak,cover,real(sum),imag(sum));
    if(t==4*d)for(auto x:local)printf(" %.17g %.17g",real(x),imag(x));
    puts("");
   }
   if(t==8*d)break;
   lap(u,Lu);acc.fill(0);m.fill(0);lb.fill(0);
   for(int i=0;i<N;i++){
    s[i]=u[i]-Lu[i]/C;
    double inv=1./sqrt(ep*ep+s[i]*s[i]);
    g[i]=s[i]*inv;bprime[i]=ep*ep*inv*inv*inv;
   }
   for(auto&e:E){
    int i=e.i,j=e.j;
    double l=g[i]+g[j],ds=s[i]-s[j];
    Z dp=psi[i]-e.t*psi[j];
    double mass=.5*e.k*(ds*ds+.5*norm(dp));
    m[i]+=mass;m[j]+=mass;
    lb[i]+=e.k*l*ds;lb[j]-=e.k*l*ds;
    Z flux=e.k*(1-gamma*l)*dp;
    acc[i]-=flux;acc[j]+=conj(e.t)*flux;
   }
   for(int i=0;i<N;i++)A[i]=m[i]*bprime[i]+lb[i];
   lap(A,La);
   double fp=.2*log((t%4==0||t%4==3)?U:V)-.8;
   for(int i=0;i<N;i++){
    p[i]=(2*u[i]-p[i])+h2*(fp*u[i]-Lu[i]+gamma*(A[i]-La[i]/C));
    prev[i]=(2.*psi[i]-prev[i])+h2*(fp*psi[i]+acc[i]);
   }
   swap(p,u);swap(prev,psi);
  }
 }
}
