// Full positions, full counter, two separate temporal slices.
#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <cstdint>
using namespace std;
using State=vector<double>;
constexpr double K=.20890894205034952,C=12*(1+K),A=84.79318771573914,G=.001;
constexpr int X=10,Y=12,W=12,R=5;
int mod(int i,int n){return (i%n+n)%n;}
struct Grid{
 int H,V,q;
 double t;
 State old,u,L,u0,v,S,Lv,B,D,a;
 Grid(bool split,int twist,double share):H(split?W:1),V(X*Y*W*H*R),q(twist),t(split?share:1),old(V),u(V),L(V),
  u0(V),v(V),S(V),Lv(V),B(V),D(V),a(V){}
 int idx(int x,int y,int i,int j,int r)const{
  return (((mod(x,X)*Y+mod(y,Y))*W+mod(i,W))*H+mod(j,H))*R+mod(r,R);
 }
 void lap(const State& f,State& o){
  for(int m=0;m<V;m++){
   int r=m%R,j=m/R%H,i=m/R/H%W,y=m/R/H/W%Y,x=m/R/H/W/Y;
   double s=0;
   for(int l:{1,-1,5,-5}){
    double b=abs(l)==1?K:1;
    s+=b*((f[m]-f[idx(x+l,y,i,j,r)])+(f[m]-f[idx(x,y+l,i,j,r+l*q*x)])
       +t*(f[m]-f[idx(x,y,i+l,j,r)])+(1-t)*(f[m]-f[idx(x,y,i,j+l,r)]));
   }
   o[m]=s;
  }
 }
 void mean(const State& f,State& o){
  for(int i=0;i<V;i+=R){
   double s=0;
   for(int j=0;j<R;j++)s+=f[i+j];
   for(int j=0;j<R;j++)o[i+j]=s/R;
  }
 }
 void step(){
  lap(u,L);mean(u,u0);lap(u0,S);
  for(int m=0;m<V;m++){
   S[m]=u0[m]-S[m]/C;
   v[m]=u[m]-u0[m];
  }
  lap(v,Lv);
  for(int m=0;m<V;m++){D[m]=v[m]*Lv[m];B[m]=S[m]*v[m];}
  mean(D,u0);lap(u0,D);lap(B,a);
  for(int m=0;m<V;m++){
   a[m]=G*(u0[m]-D[m]/C+S[m]*Lv[m]+a[m]);
   old[m]=2*u[m]-old[m]+.04*(-L[m]+u[m]*(-1+.2*log(abs(u[m])))+a[m]);
  }
  swap(old,u);
 }
};
int main(){
 for(int q:{1,0,-1})for(double t:{.5,.25}){
  Grid base(false,q,t),lift(true,q,t),probe(true,q,t);
  uint32_t z=194837;
  auto rand=[&](){z=z*1664525u+1013904223u;return 3*(z/4294967296.-.5);};
  for(int m=0;m<base.V;m++){
   int i=m/R%W,y=m/R/W%Y,x=m/R/W/Y;
   double u=(x+y+i)%2?-A:A;
   base.u[m]=u+rand();base.old[m]=u+rand();
  }
  vector<int> proj(lift.V);
  for(int m=0;m<lift.V;m++){
   int r=m%R,j=m/R%W,i=m/R/W%W,y=m/R/W/W%Y,x=m/R/W/W/Y;
   int n=proj[m]=base.idx(x,y,i+j,0,r);
   lift.u[m]=base.u[n];lift.old[m]=base.old[n];
  }
  probe.old=lift.old;probe.u=lift.u;
  probe.u[probe.idx(0,0,0,0,0)]+=1.;
  for(int tick=1;tick<=8;tick++){
   base.step();lift.step();probe.step();
   double worst=0,acc=0,size=0;
   for(int m=0;m<lift.V;m++){
    worst=max(worst,abs(lift.u[m]-base.u[proj[m]]));
    acc=max(acc,abs(lift.a[m]-base.a[proj[m]]));
    size=max(size,abs(lift.a[m]));
   }
   int a=probe.idx(0,0,0,5,0),b=probe.idx(0,0,2,3,0);
   printf("%d %.2f %d %.16g %.16g %.16g %.16g\n",q,t,tick,worst,acc,size,probe.u[a]-probe.u[b]);
   if(!isfinite(probe.u[a])||worst>1.e-10||acc>1.e-10||size<1.e-6)return 1;
   if(tick==1 && abs(probe.u[a]-probe.u[b])<.01)return 2;
  }
 }
}
