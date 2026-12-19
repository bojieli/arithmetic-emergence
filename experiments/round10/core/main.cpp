#include <array>
#include <vector>
#include <complex>
#include <cmath>
#include <map>
#include <cstdio>
using namespace std;
using C=complex<double>;using Q=array<int,4>;using V=vector<C>;
void run(int R,double A,int sub){
 vector<Q> q{{0,0,0,0}};vector<int>d{0};map<Q,int> id{{q[0],0}};vector<array<int,6>>e;
 for(int i=0;i<(int)q.size();i++){
  auto [x,y,w,z]=q[i];array<Q,6>nb{{{x+1,y,w,z},{x-1,y,w,z},{x,y+1,w,(z+x+120)%12},{x,y-1,w,(z-x+120)%12},{x,y,w+1,z},{x,y,w-1,z}}};
  array<int,6> r;int k=0;
  for(auto b:nb){if(!id.count(b)&&d[i]<R){id[b]=q.size();q.push_back(b);d.push_back(d[i]+1);}r[k++]=id.count(b)?id[b]:-1;}e.push_back(r);
 }
 int n=q.size();V u(n,1.),v(n),s(n),b(n);u[0]=A;
 auto deriv=[&](const V&f){for(int i=0;i<n;i++){C a=(5+norm(f[i]))*f[i];for(int j:e[i])a-=j<0?C(1.):f[j];b[i]=C(a.imag(),-a.real());}};
 double E0=0,drift=0,minCore=1,last=0,peak=0,esc=0;
 for(int t=0;t<=sub*4;t++){
 if(t%(sub/100)==0){
 double E=0,core=0,out=0;for(int i=0;i<n;i++){
 double h=.5*pow(norm(u[i])-1,2);for(int j:e[i])h+=(j<0?1.:.5)*norm(u[i]-(j<0?C(1.):u[j]));
 E+=h;if(d[i]<=1)core+=h;if(d[i]>=4)out+=h;}
 if(!t)E0=E;drift=max(drift,abs(E/E0-1));minCore=min(minCore,core/E);last=core/E;peak=norm(u[0]);esc=out/E;}
 if(t==sub*4)break;
 v=u; s=u;
 for(int k=0;k<4;k++){deriv(v);for(int i=0;i<n;i++){s[i]+=b[i]*((k==0||k==3?1.:2.)/(6*sub));v[i]=u[i]+b[i]*((k==2?1.:.5)/sub);}}
 u.swap(s);}
 printf("%d %g %d %d %.12g %.12g %.12g %.12g %.12g %.12g\n",R,A,sub,n,E0,drift,minCore,last,peak,esc);
}
int main(){for(double a:{1.1,3.,5.}){run(8,a,200);run(12,a,200);run(12,a,400);}}
