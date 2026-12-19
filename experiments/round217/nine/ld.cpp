int twist; constexpr int M=MOD;
#include "tile.inc"
#include <vector>
constexpr int S=3240*M;
using Field=array<long double,S>;
struct State {Field u{},p{};};
constexpr double eps=.125,dt=.025,k=K*eps*eps,J=1+K-k;
int no(int x,int y,int w,int z){return (((x+18)%18*18+(y+18)%18)*10+(w+10)%10)*M+(z+252)%M;}
int step(int i,int a,int flip){
 int x=i/(180*M),y=i/(10*M)%18,w=i/M%10,z=i%M;
 if(abs(a)==1)x+=a;
 if(abs(a)==2){y+=a/2;if(flip&1)z=3*((z/3+(a/2)*x+18)%3)+z%3;else z+=3*x*(a/2);}
 if(abs(a)==3){w+=a/3;if((w<0||w>=10)&&(flip&2)){if(flip&1)z=3*(z/3)+(z%3+3+a/3)%3;else z+=a/3;}}
 return no(x,y,w,z);
}
struct Graph {
 int to[S][6][3];
 Graph(int flip){
  for(int i=0;i<S;i++)for(int a=0;a<6;a++){
   int j=i,h=(a%2?-1:1)*(1+a/2);
   for(int t=1;t<=5;t++){
    j=step(j,h,flip);if(t==1||t>=4)to[i][a][t==1?0:t-3]=j;
   }
   auto parity=[](int l){return (l/(180*M)+l/(10*M)%18+l/M%10)%2;};
   if(parity(i)==parity(to[i][a][0])||parity(i)==parity(to[i][a][2]))abort();
   if(step(to[i][a][0],-h,flip)!=i)abort();
  }
 }
 int count(int i,int j,int n){
  if(n==0)return i==j;
  int c=0;for(auto &a:to[i])c+=count(a[0],j,n-1);return c;
 }
 long double lap(const Field&x,int i){
  long double t=0;for(auto &a:to[i])t+=k*(x[i]-x[a[0]])+J*(x[i]-x[a[2]]);
  return t;
 }
 void advance(State &s,int n,double gam){
  Field av{},v{},B{},der{},F{},src{};
  double gn=g[n%4],gn1=g[(n+1)%4];
  for(int i=0;i<S;i+=M){
   long double u=0;for(int l=i;l<i+M;l++)u+=s.u[l];
   for(int l=i;l<i+M;l++)av[l]=u/M;
  }
  for(int i=0;i<S;i++){
   long double diff=lap(av,i)/C,t=gn*(av[i]-diff),f=1/sqrt(1+t*t);
   v[i]=s.u[i]-diff;B[i]=t*f;der[i]=gn*f*f*f;
   if(abs(eps*gn*s.u[i])>=1)abort();
  }
  for(int i=0;i<S;i+=M){
   long double t=0;
   for(int l=i;l<i+M;l++){
    long double den=0,z=0;
    for(auto &a:to[l])for(int h=0;h<2;h++){
     int j=a[h];long double w=k*(h?.2:.8),r=v[l]-v[j];
     den+=w*r*r;z+=w*(B[l]+B[j])*r;
    }
    F[l]=z;t+=z+.5*der[l]*den;
   }
   long double b=gn*(av[i]-lap(av,i)/C);
   for(int l=i;l<i+M;l++)src[l]=gam*t/M-pow(eps,4)*pow(b,5)/gn;
  }
  for(int i=0;i<S;i+=M){
   long double avg=0;for(int l=i;l<i+M;l++)avg+=F[l];
   long double f=src[i]-lap(src,i)/C-gam*avg/M;
   for(int l=i;l<i+M;l++)s.p[l]+=dt*(n?.5+.5:.5)*gn*gn/(eps*eps)*(-lap(s.u,l)+gam*F[l]+f);
  }
  for(int i=0;i<S;i++)s.u[i]+=dt*s.p[i]/(gn*gn1);
 }
};
#include <memory>
int main(){
 cout<<setprecision(17);
 auto a=make_unique<Graph>(2),b=make_unique<Graph>(3);
 static State x,y;
 for(double amp:{-.5,-.25,.25,.5})for(double gamma:{.016,.064}){
  x.u.fill(0);x.p.fill(0);int i=no(7,8,4,0);x.u[i]=amp;y=x;
  for(int n=0;n<4;n++){
   a->advance(x,n,gamma);b->advance(y,n,gamma);
   auto d=y.u[i]-x.u[i];
   cout<<amp<<" "<<gamma<<" "<<n+1<<" "<<d/(amp*amp*gamma)<<endl;
  }
 }
}
