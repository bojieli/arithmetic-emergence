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
 int L,X,Y,N,V,q;
 vector<array<int,12>> adj;
 Field w,S,Lw,F,p,r;
 Model(int l,int Q,int M=100):L(l),X(10),Y(M),N(5*l),V(10*M*N),q(Q),adj(V),w(V),S(V),Lw(V),F(V),p(V),r(V){
  for(int i=0;i<V;i++){
   int x=i/N/Y,y=(i/N)%Y,n=i%N,z=0;
   for(int h:{1,5})for(int d:{h,-h}){
    adj[i][z++]=idx(x+d,y,n);
    adj[i][z++]=idx(x,y+d,n-d*x*q*L);
    adj[i][z++]=idx(x,y,n+d);
   }
  }
 }
 int idx(int x,int y,int n)const{return (((x+X)%X)*Y+(y+Y)%Y)*N+(n+N*30)%N;}
 double lap(const Field& u,int i)const{
  auto &j=adj[i];double a=0,b=0;
  for(int k=0;k<6;k++){a+=u[i]-u[j[k]];b+=u[i]-u[j[k+6]];}
  return K*a+b;
 }
 void mean(const Field&u,Field&out){
  for(int g=0;g<V;g+=N)for(int a=g;a<g+L;a++){
   double s=0;
   for(int i=a;i<a+N;i+=L)s+=u[i];
   for(int i=a;i<a+N;i+=L)out[i]=.2*s;
  }
 }
 static constexpr double rho=.04/12;
 void D(const Field&u,Field&out){
  Field lu(V);
  for(int i=0;i<V;i++)lu[i]=lap(u,i);
  for(int i=0;i<V;i++)out[i]=lu[i]-rho*lap(lu,i);
 }
 void extra(const Field&v){
  mean(v,p);
  for(int i=0;i<V;i++){
   w[i]=v[i]-p[i];
   S[i]=p[i]-lap(p,i)/C;
   F[i]=w[i]*w[i];
  }
  D(w,Lw);D(F,r);
  for(int i=0;i<V;i++)r[i]=w[i]*Lw[i]-.5*r[i];
  mean(r,p);
  for(int i=0;i<V;i++){
   double d=1/sqrt(1+S[i]*S[i]); S[i]*=d;p[i]*=d*d*d;
   F[i]=S[i]*w[i];
  }
  Field DS(V);
  D(F,r);D(S,DS);
  for(int i=0;i<V;i++)r[i]+=p[i]-lap(p,i)/C+S[i]*Lw[i]-w[i]*DS[i];
 }
 void launch(Field&v,int a,int b,double e){
  int ds[5]={10,6,2,-2,-6};
  double tau=2*acos(-1.);
  for(int x=0;x<X;x++)for(int i=0;i<N;i++){
   if(x%5==a)v[idx(x,12,i)]=e*cos(tau*((4*i)%N)/N);
   if(b>=0)v[idx(x,12+ds[b],i)]=e*cos(tau*((3*i)%N)/N);
  }
 }
 void emit(const Field&v,double scale=1.){
  vector<double> profile(L);
  for(int i=0;i<V;i++)profile[i%L]+=v[i]*scale*(Y/10)/5.;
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
    int parity=(i/N/Y+i/N%Y+i%N)%2;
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
#ifndef VERIFY
int main(int argc,char**argv){
 Model sys(atoi(argv[1]),atoi(argv[2]));
 for(int a=-1;a<5;a++)for(int b=-1;b<5;b++)
  sys.run(a,b,atof(argv[3]),atof(argv[4]));
}
#endif
