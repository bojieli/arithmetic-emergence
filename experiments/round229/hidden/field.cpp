int twist=2; constexpr int M=MOD;
#include "tile.inc"
#include <vector>
constexpr int S=1440*M;
using Field=array<double,S>;
struct State {Field u{},p{};};
constexpr double eps=.125,dt=.025,k=K*eps*eps,J=1+K-k;
int no(int x,int y,int w,int z){return (((x+12)%12*12+(y+12)%12)*10+(w+10)%10)*M+(z+120)%M;}
int step(int i,int a,int flip){
 int x=i/(120*M),y=i/(10*M)%12,w=i/M%10,z=i%M;
 if(abs(a)==1)x+=a;
 if(abs(a)==2){y+=a/2;z+=(twist==3?(x*x)%5:twist*x)*(a/2);}
 if(abs(a)==3){w+=a/3;if((w<0||w>=10)&&z%2)z+=flip*2*(a/3);}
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
   auto parity=[](int l){return (l/(120*M)+l/(10*M)%12+l/M%10)%2;};
   if(parity(i)==parity(to[i][a][0])||parity(i)==parity(to[i][a][2]))abort();
   if(step(to[i][a][0],-h,flip)!=i)abort();
  }
 }
 int count(int i,int j,int n){
  if(n==0)return i==j;
  int c=0;for(auto &a:to[i])c+=count(a[0],j,n-1);return c;
 }
 double lap(const Field&x,int i){
  double t=0;for(auto &a:to[i])t+=k*(x[i]-x[a[0]])+J*(x[i]-x[a[2]]);
  return t;
 }
 void advance(State &s,int n,double gam){
  Field av{},v{},B{},D{},F{},src{};
  double gn=g[n%4],gn1=g[(n+1)%4];
  for(int i=0;i<S;i+=M){
   double u=0;for(int l=i;l<i+M;l++)u+=s.u[l];
   for(int l=i;l<i+M;l++)av[l]=u/M;
  }
  for(int i=0;i<S;i++){
   double diff=lap(av,i)/C,t=gn*(av[i]-diff),f=1/sqrt(1+t*t);
   v[i]=s.u[i]-diff;B[i]=t*f;D[i]=gn*f*f*f;
   if(abs(eps*gn*s.u[i])>=1)abort();
  }
  for(int i=0;i<S;i+=M){
   double t=0;
   for(int l=i;l<i+M;l++){
    double den=0,z=0;
    for(auto &a:to[l])for(int h=0;h<2;h++){
     int j=a[h];double w=k*(h?.2:.8),r=v[l]-v[j];
     den+=w*r*r;z+=w*(B[l]+B[j])*r;
    }
    F[l]=z;t+=z+.5*D[l]*den;
   }
   double b=gn*(av[i]-lap(av,i)/C);
   for(int l=i;l<i+M;l++)src[l]=gam*t/M-pow(eps,4)*pow(b,5)/gn;
  }
  for(int i=0;i<S;i+=M){
   double avg=0;for(int l=i;l<i+M;l++)avg+=F[l];
   double f=src[i]-lap(src,i)/C-gam*avg/M;
   for(int l=i;l<i+M;l++)s.p[l]+=dt*(n?.5+.5:.5)*gn*gn/(eps*eps)*(-lap(s.u,l)+gam*F[l]+f);
  }
  for(int i=0;i<S;i++)s.u[i]+=dt*s.p[i]/(gn*gn1);
 }
};
#include <algorithm>
#include <random>
#include <fstream>
#include <memory>
long walks(const Graph& a,int source){
 vector<long> p(S);p[source]=1;
 for(int t=0;t<10;t++){
  vector<long> q(S);
  for(int i=0;i<S;i++)for(auto &j:a.to[i])q[j[0]]+=p[i];
  p.swap(q);
 }
 return p[source];
}
int main(){
 auto a=make_unique<Graph>(0),b=make_unique<Graph>(1);
 cout<<setprecision(17);
 for(int i:{0,1})cout<<"walks "<<i<<" "<<walks(*a,i)<<" "<<walks(*b,i)<<endl;
 int i=no(4,3,6,0);
 for(int test:{0,1,2}){
  State s{};
  s.u[i]=.5;
  if(test==1)for(int j=0;j<S;j++){
   s.u[j]=.03*sin(.34*(j%2?j/10:j));s.p[j]=.02*cos(.73*(j%2?j/10:j));
  }
  if(test==2)for(int j=1;j<10;j+=2)s.u[i+j]=.25;
  State t=s;double worst=0,passive=0;
  for(int n=0;n<120;n++){
   if(test==1){
    int j=(n*338+56)%S;
    s.p[j]+=.05*cos(n);t.p[j]+=.05*cos(n);
   }
   a->advance(s,n,.032);b->advance(t,n,.032);
   for(int j=0;j<S;j++){
    worst=max(worst,max(abs(s.u[j]-t.u[j]),abs(s.p[j]-t.p[j])));
    if(j%2)passive=max(passive,abs(s.u[j]));
   }
  }
  cout<<"same "<<test<<" "<<worst<<" "<<passive<<endl;
 }
 for(double gamma:{0.,.032})for(double h:{-.05,.05,-.5,.5,-1.,1.}){
  State s{};s.u[i+1]=h;State t=s;
  for(int n=0;n<40;n++){
   a->advance(s,n,gamma);b->advance(t,n,gamma);
   cout<<"odd "<<gamma<<" "<<h<<" "<<n+1<<" "<<(s.u[i+1]-t.u[i+1])/h<<" "<<(s.u[i]-t.u[i])/(h*h)<<endl;
  }
 }
}
