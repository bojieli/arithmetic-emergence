#include <algorithm>
#include <array>
#include <vector>
#include <cmath>
#include <cstdio>
using namespace std;
constexpr double K=.20890894205034952,C=12*(1+K),U=84.79318771573914,g=.001,dt2=.04;
constexpr int X=10,Y=100,W=60,Z=5,N=X*Y*W*Z;
typedef vector<double> F;
struct Edge{int a,b;double v;};
vector<Edge> edges;
int site(int x,int y,int w,int z){return ((((x+X)%X)*Y+(y+Y)%Y)*W+(w+W)%W)*Z+(z+Z*10)%Z;}
F P(const F&u){
 F p(N);
 for(int i=0;i<N;i+=Z){
  double s=0;for(int j=i;j<i+Z;j++)s+=u[j];
  for(int j=i;j<i+Z;j++)p[j]=s/5;
 }
 return p;
}
F Lap(const F&u){
 F l(N);
 for(auto [i,j,k]:edges){
  double d=k*(u[i]-u[j]);l[i]+=d;l[j]-=d;
 }
 return l;
}
double interaction(const F&u,F&force){
 F s=P(u),l=Lap(s),w(N),n(N),p(N);
 for(int j=0;j<N;j++){w[j]=u[j]-s[j];s[j]-=l[j]/C;}
 double v=0,cor=0;
 for(auto [i,j,k]:edges){
  double a=k*(w[i]-w[j]),b=s[i]*w[i]-s[j]*w[j];
  double y=a*b-cor,t=v+y;cor=t-v-y;v=t;
  n[i]+=s[i]*a+k*b;n[j]-=s[j]*a+k*b;
  p[i]+=w[i]*a;p[j]-=w[j]*a;
 }
 F pn=P(n),ps=P(p),lp=Lap(ps);
 for(int i=0;i<N;i++)force[i]=g*(n[i]-pn[i]+ps[i]-lp[i]/C);
 return -g*v;
}
F advance(const F&u,const F&prev){
 F x(N),l=Lap(u);interaction(u,x);
 for(int i=0;i<N;i++){
  double v=u[i];x[i]=2*v-prev[i]+dt2*(x[i]-l[i]+v*(.1*log(max(v*v,1e-100))-1));
 }
 return x;
}
void test(){
 F u(N),d(N),v(N),w(N),f(N);
 for(int i=0;i<N;i++){
   u[i]=.37*sin(i*.07)+.43*cos(i*.21)+.14*cos(i*.393);
   d[i]=.2*cos(i*.14)+.34*sin(i*.33)+.12*sin(i*.71);
 }
 interaction(u,f);
 double dot=0;
 for(int i=0;i<N;i++)dot-=f[i]*d[i];
 for(double eps:{.02,.01,.005}){
   for(int j=0;j<N;j++){v[j]=u[j]+eps*d[j];w[j]=u[j]-eps*d[j];}
   double a=interaction(v,f),b=interaction(w,f);
   printf("derivative %.17g %.17g %.17g\n",eps,dot,(a-b)/(2*eps));
 }
 for(int charged=0;charged<=1;charged++){
  fill(u.begin(),u.end(),0);fill(v.begin(),v.end(),0);
  for(int z=0;z<5;z++){
   double t=cos(2*acos(-1.)*z/5);
   u[site(0,5,0,z)]=t;
   v[site(0,5,0,z)]=t;
   v[site(0,0,0,z)]=charged?t:1;
  }
  F past(N),a=advance(u,past),b=advance(v,past);
  int hit=site(0,10,0,0);
  double far=0;
  for(int i=0;i<N;i++){int y=i/(W*5)%Y;if(y>10 && y<Y-10)far=max(far,abs(a[i]-b[i]));}
  printf("range %d %.17g %.17g %.17g\n",charged,b[hit]-a[hit],-dt2*g/C/(charged?2:1),far);
 }
}
int main(){
 for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int w=0;w<W;w++)for(int z=0;z<Z;z++){
  int i=site(x,y,w,z);
  for(int t:{1,5}){
   double k=t==1?K:1.;
   edges.push_back({i,site(x+t,y,w,z),k});edges.push_back({i,site(x,y+t,w,z+x*t),k});edges.push_back({i,site(x,y,w+t,z),k});
  }
 }
 test();
 const double tau=2*acos(-1.);
 for(int a=-1;a<5;a++)for(int b=-1;b<5;b++){
  F u(N),prev(N);
  int ds[5]={10,6,2,-2,-6};
  for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int w=0;w<W;w++)for(int z=0;z<Z;z++){
   int i=site(x,y,w,z);
   u[i]=prev[i]=((x+y+w)%2?-U:U);
   if(y==12 && x%5==a)u[i]+=10*cos(tau*(4.*w/W+z*.2));
   if(b>=0 && y==12+ds[b])u[i]+=10*cos(tau*(3.*w/W+z*.4));
  }
  for(int t=0;t<=2;t++){
   printf("trial %d %d %d",a,b,t);
   for(int w=0;w<W;w++){
    double s=0,c=0;
    for(int x=0;x<X;x++)for(int y=0;y<Y;y+=2)for(int z=0;z<Z;z++){
     double v=u[site(x,y,w,z)]+u[site(x,y+1,w,z)];
     double diff=v-c,z1=s+diff;c=z1-s-diff;s=z1;
    }
    printf(" %.17g",s*2.);
   }
   printf("\n");
   if(t<2){F v=advance(u,prev);prev.swap(u);u.swap(v);}
  }
 }
}
