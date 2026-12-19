#include <algorithm>
#include <array>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdint>
using namespace std;
using Coord=array<int,4>;
int mod(int i,int n){return (i%n+n)%n;}
constexpr int X=13,Y=12,W=11,N=X*Y*W;
int idx(Coord p){return (((p[0]+1)*X+mod(p[1],X))*Y+mod(p[2],Y))*W+mod(p[3],W);}
struct Term{int da,db;double value;};
double h(int i){return i==0?.2:1.;}
double u[4*N],force[4*N];
vector<Term> c[4];
void solve(double e,int driven){
 double K=.20890894205034952*e*e,H=1+.20890894205034952-K;
 c[0]={{0,0,-1}};
 for(int j=1;j<=3;j++){
  c[j]={{0,0,K}};
  for(int l=-2;l<=2;l++)for(int k=-2;k<=2;k++)c[j].push_back({l+k,l-k,H});
 }
 uint32_t z=15917;
 auto rand=[&](){z=z*1664525u+1013904223u;return (z/4294967296.-.5);};
 for(int i=0;i<2*N;i++){u[i]=rand();force[N+i]=driven*rand();}
 for(int t=0;t<=1;t++)for(int i=0;i<N;i++){
  Coord x={t,i/Y/W,i/W%Y,i%W};
  int p=idx(x);
  double L=0;
  for(int j=1;j<=3;j++)for(int d:{-5,-1,1,5}){
   x[j]+=d;L+=(abs(d)==1?K:H)*(u[p]-u[idx(x)]);x[j]-=d;
  }
  u[p+N]=2*u[p]-u[p-N]+.04*(force[p]-L);
 }
 auto stress=[](int mu,int nu,Coord pos){
  long double sum=0;
  for(auto a:c[mu])for(auto b:c[nu])for(int s:{-1,1})for(int t:{-1,1}){
   auto l=pos,r=pos;
   l[mu]+=a.da+(s>0);r[mu]+=a.db+(s<0);
   l[nu]+=b.da+(t>0);r[nu]+=b.db+(t<0);
   sum-=s*t*a.value*b.value*u[idx(l)]*u[idx(r)];
  }
  return double(sum/(4*h(mu)*h(nu)));
 };
 auto source=[](int nu,Coord pos){
  long double sum=0;
  for(auto a:c[nu])for(int s:{-1,1}){
   auto l=pos,r=pos;
   l[nu]+=a.da+(s>0);r[nu]+=a.db+(s<0);
   int i=idx(l),j=idx(r);
   sum+=s*a.value*(force[i]*u[j]-u[i]*force[j]);
  }
  return double(sum/(4*h(nu)));
 };
 for(int nu=0;nu<4;nu++){
  double err=0,sym=0,peak=0;
  for(int i=0;i<N;i+=17){
   Coord x={0,i/Y/W,i/W%Y,i%W};
   double residual=0;
   for(int mu=0;mu<4;mu++){
    double f=stress(mu,nu,x);
    sym=max(sym,abs(f-stress(nu,mu,x)));
    x[mu]--;residual+=(f-stress(mu,nu,x))/h(mu);x[mu]++;
   }
   double j=source(nu,x);
   err=max(err,abs(residual-j));peak=max(peak,abs(j));
  }
  printf("%.10g %d %d %.15g %.15g %.15g\n",e,driven,nu,err,sym,peak);
  if(err>1e-10||sym>1e-10||driven&&peak<.01)exit(1);
 }
}
int main(){for(double e:{1.,.125,.0078125})for(int force:{0,1})solve(e,force);}
