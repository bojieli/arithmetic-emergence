// Adapted R107/arithmetic/solve.cpp. Extra axes retained through parity.
#include <array>
#include <vector>
#include <cstdlib>
#include <cstdio>
#include <cmath>
#include <algorithm>
using namespace std;
using Field=vector<double>;
constexpr double K=.20890894205034952,C=12*(1+K),U0=84.79318771573914,h2=.04;
double f(double x){return x*(.1*log(max(x*x,1e-100))-1);}
double diff(double u,double v){
 if(!v)return 0;
 if(abs(v)>.5*abs(u))return f(u+v)-f(u);
 return (.2*log(abs(u))-1)*v+.2*(u+v)*log1p(v/u);
}
struct Model{
 static constexpr int L=24,X=10,Y=40,N=5*L,Z=X*Y*N;
 int d,P,V,q;
 double s;
 vector<array<int,12>> adj;
 Field w,S,Lw,F,p,r;
 Model(int D,int Q):d(D),P(D>3?2:1),V(Z*P),q(Q),s(3./D),adj(V),w(V),S(V),Lw(V),F(V),p(V),r(V){
  for(int i=0;i<V;i++){
   int x=i/N/Y%X,y=(i/N)%Y,n=i%N,z=0;
   for(int h:{1,5})for(int t:{h,-h}){
    int j=i/Z*Z;
    adj[i][z++]=j+idx(x+t,y,n);
    adj[i][z++]=j+idx(x,y+t,n-t*x*q*L);
    adj[i][z++]=j+idx(x,y,n+t);
   }
  }
 }
 int idx(int x,int y,int n)const{return (((x+X)%X)*Y+(y+Y)%Y)*N+(n+N*30)%N;}
 double lap(const Field& u,int i)const{
  auto &j=adj[i];double a=0,b=0;
  for(int k=0;k<6;k++){
   if(d==2 && k%3==2)continue;
   a+=u[i]-u[j[k]];b+=u[i]-u[j[k+6]];
  }
  double hidden=d>3?2*(d-3)*(1+K)*(u[i]-u[(i+Z)%V]):0;
  return s*(K*a+b+hidden);
 }
 void mean(const Field&u,Field&out){
  for(int g=0;g<V;g+=N)for(int a=g;a<g+L;a++){
   double b=0;
   for(int i=a;i<a+N;i+=L)b+=u[i];
   for(int i=a;i<a+N;i+=L)out[i]=.2*b;
  }
 }
 void extra(const Field&v){
  mean(v,p);
  for(int i=0;i<V;i++){
   w[i]=v[i]-p[i];
   S[i]=p[i]-lap(p,i)/C;
  }
  for(int i=0;i<V;i++){
   Lw[i]=lap(w,i);r[i]=w[i]*Lw[i];F[i]=S[i]*w[i];
  }
  mean(r,p);
  for(int i=0;i<V;i++)r[i]=p[i]-lap(p,i)/C+S[i]*Lw[i]+lap(F,i);
 }
 void launch(Field&v,int a,int b,double e){
  int ds[5]={10,6,2,-2,-6};
  double tau=2*acos(-1.);
  for(int x=0;x<X;x++)for(int i=0;i<N;i++){
   if(x%5==a)v[idx(x,12,i)]=e*cos(tau*((4*i)%N)/N);
   if(b>=0)v[idx(x,12+ds[b],i)]=e*cos(tau*((3*i)%N)/N);
  }
  if(P==2)copy(v.begin(),v.begin()+Z,v.begin()+Z);
 }
 void emit(const Field&v,double scale=1.){
  vector<double> profile(L);
  for(int i=0;i<V;i++)profile[i%L]+=v[i]*scale*10/P/5.;
  if(fwrite(profile.data(),sizeof(double),L,stdout)!=size_t(L))exit(2);
 }
 void run(int a,int b,double e,double g){
  Field v(V),past(V);
  launch(v,a,b,e);
  double U=U0,Uold=U0;
  emit(v);
  for(int tick=0;tick<2;tick++){
   extra(v);
   for(int i=0;i<V;i++){
    int parity=(i/N/Y+i/N%Y+i%N+i/Z)%2;
    double m=diff(parity?-U:U,v[i]);
    past[i]=2*v[i]-past[i]+h2*(m-lap(v,i)+g*r[i]);
   }
   double n=2*U-Uold+h2*(f(U)-C*U);
   Uold=U;U=n;
   v.swap(past);
   emit(v);
   if(tick)emit(r,h2*g);
  }
 }
};
int main(int argc,char**argv){
 Model sys(atoi(argv[1]),atoi(argv[2]));
 for(int a=-1;a<5;a++)for(int b=-1;b<5;b++)
  sys.run(a,b,10,.001);
}
