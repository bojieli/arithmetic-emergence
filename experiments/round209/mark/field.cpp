#include "tile.inc"
#include <vector>
constexpr int W=WIDTH; constexpr int S=25000*W/10;
using Field=array<double,S>;
struct State {Field u{},p{};};
constexpr double eps=.125,dt=.025,k=K*eps*eps,J=1+K-k;
int no(int x,int y,int w,int z){return (((x+50)%50*10+(y+10)%10)*W+(w+W)%W)*5+(z+50)%5;}
int step(int i,int a,int flip){
 int x=i/(50*W),y=i/(5*W)%10,w=i/5%W,z=i%5;
 if(abs(a)==1)x+=a;
 if(abs(a)==2){y+=a/2;z+=x*(a/2);}
 if(abs(a)==3){w+=a/3;if(w<0||w>=W){x+=a/3*10*(flip/5);z+=a/3*(flip%5);}}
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
   auto parity=[](int l){return (l/(50*W)+l/(5*W)%10+l/5%W)%2;};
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
  for(int i=0;i<S;i+=5){
   double u=0;for(int l=i;l<i+5;l++)u+=s.u[l];
   for(int l=i;l<i+5;l++)av[l]=u/5;
  }
  for(int i=0;i<S;i++){
   double diff=lap(av,i)/C,t=gn*(av[i]-diff),f=1/sqrt(1+t*t);
   v[i]=s.u[i]-diff;B[i]=t*f;D[i]=gn*f*f*f;
   if(abs(eps*gn*s.u[i])>=1)abort();
  }
  for(int i=0;i<S;i+=5){
   double t=0;
   for(int l=i;l<i+5;l++){
    double den=0,z=0;
    for(auto &a:to[l])for(int h=0;h<2;h++){
     int j=a[h];double w=k*(h?.2:.8),r=v[l]-v[j];
     den+=w*r*r;z+=w*(B[l]+B[j])*r;
    }
    F[l]=z;t+=z+.5*D[l]*den;
   }
   double b=gn*(av[i]-lap(av,i)/C);
   for(int l=i;l<i+5;l++)src[l]=gam*t/5-pow(eps,4)*pow(b,5)/gn;
  }
  for(int i=0;i<S;i+=5){
   double avg=0;for(int l=i;l<i+5;l++)avg+=F[l];
   double f=src[i]-lap(src,i)/C-gam*avg/5;
   for(int l=i;l<i+5;l++)s.p[l]+=dt*(n?.5+.5:.5)*gn*gn/(eps*eps)*(-lap(s.u,l)+gam*F[l]+f);
  }
  for(int i=0;i<S;i++)s.u[i]+=dt*s.p[i]/(gn*gn1);
 }
};
#include <memory>
int main(){
 cout<<setprecision(17);
 static State refs[5],t;
 for(double gamma:{0.,.032})for(int two:{0,1})for(int f=0;f<25;f++){
  auto graph=make_unique<Graph>(f);
  for(int i=0;i<S;i++){
   int x=i/(50*W),z=i%5;
   t.u[i]=.1*cos(tau*(x/50.+z/5.))+.07*two*cos(tau*2*z/5.);
   t.p[i]=0;
  }
  graph->advance(t,0,gamma);
  int c=(f/5+f%5)%5;
  double worst=0;
  if(f<5)refs[c]=t;
  for(int i=0;i<S;i++)worst=max(worst,max(abs(t.u[i]-refs[c].u[i]),abs(t.p[i]-refs[c].p[i])));
  cout<<W<<" "<<gamma<<" "<<two<<" "<<f<<" "<<worst;
  for(int j=0;j<5;j++)cout<<" "<<t.u[j+5*(W==20?10:0)];
  cout<<endl;
 }
}
