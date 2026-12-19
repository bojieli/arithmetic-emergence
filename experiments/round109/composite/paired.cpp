// Derived from R107/arithmetic/solve.cpp. Explicit w and z coordinates.
#include <array>
#include <vector>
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
int mod(int a,int n){int u=a%n;return u<0?u+n:u;}
struct Model{
 int P,X,Y,N,V,q;
 vector<array<int,12>> adj;
 Field w,S,Lw,F,p,r;
 Model(int counters,int samples,int twist):P(counters),X(2*P),Y(20),N(samples),V(X*Y*P*N),q(twist),
 adj(V),w(V),S(V),Lw(V),F(V),p(V),r(V){
  for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int z=0;z<P;z++)for(int n=0;n<N;n++){
   int i=idx(x,y,z,n),k=0;
   for(int h:{1,5})for(int d:{h,-h}){
    adj[i][k++]=idx(x+d,y,z,n);
    adj[i][k++]=idx(x,y+d,z+d*x*q,n);
    adj[i][k++]=idx(x,y,z,n+d);
   }
  }
 }
 int idx(int x,int y,int z,int n)const{return ((mod(x,X)*Y+mod(y,Y))*P+mod(z,P))*N+mod(n,N);}
 double lap(const Field& u,int i)const{
  auto &j=adj[i];double a=0,b=0;
  for(int k=0;k<6;k++){a+=u[i]-u[j[k]];b+=u[i]-u[j[k+6]];}
  return K*a+b;
 }
 void mean(const Field&u,Field&out){
  for(int g=0;g<V;g+=N*P)for(int a=g;a<g+N;a++){
   double s=0;
   for(int i=a;i<a+N*P;i+=N)s+=u[i];
   for(int i=a;i<a+N*P;i+=N)out[i]=s/P;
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
  double tau=2*acos(-1.);
  for(int x=0;x<X;x++)for(int z=0;z<P;z++)for(int i=0;i<N;i++){
   if(x%P==a)v[idx(x,8,z,i)]=e*((z==0)-1./P)*cos(tau*((4*i)%N)/N);
   if(b>=0)v[idx(x,10,z,i)]=e*cos(tau*((5*i*P+b*z*N)%(P*N))/(N*P));
  }
 }
 void emit(const Field&v,double U,bool force=false,double scale=1.){
  vector<double> profile(N),coarse(N),paired(N),qc(N);
  for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int z=0;z<P;z++){
   int h=idx(x,y,z,0);
   for(int n=0;n<N;n++){
    profile[n]+=v[h+n];
    if(!force){
     int i=(n+N/4)%N,j=(n+N/5)%N,l=(i+N/5)%N;
     double bg=(x+y+n)%2?-U:U;
     auto rd=[&](int k){return nearbyint(ldexp(bg+v[h+k],36));};
     paired[n]+=(v[h+n]-v[h+i])-(v[h+j]-v[h+l]);
     qc[n]+=(rd(n)-rd(i))-(rd(j)-rd(l));
    }
    if(!force)coarse[n]+=nearbyint(ldexp(((x+y+n)%2?-U:U)+v[h+n],36));
   }
  }
  for(int n=0;n<N;n++){profile[n]*=10.*scale/P;coarse[n]*=ldexp(10./P,-36);}
  fwrite(profile.data(),sizeof(double),N,stdout);
  if(!force){
   for(int n=0;n<N;n++){paired[n]*=10./P;qc[n]*=ldexp(10./P,-36);}
   fwrite(coarse.data(),sizeof(double),N,stdout);
   fwrite(paired.data(),sizeof(double),N,stdout);
   fwrite(qc.data(),sizeof(double),N,stdout);
  }
 }
 void run(int a,int b,double e,double g){
  Field v(V),past(V);
  launch(v,a,b,e);
  double U=U0,Uold=U0;
  emit(v,U);
  for(int tick=0;tick<2;tick++){
   extra(v);
   for(int i=0;i<V;i++){
    int parity=(i/N/P/Y+i/N/P%Y+i%N)%2;
    double m=diff(parity?-U:U,v[i]);
    past[i]=2*v[i]-past[i]+h2*(m-lap(v,i)+g*r[i]);
   }
   double n=2*U-Uold+h2*(f(U)-C*U);
   Uold=U;U=n;
   v.swap(past);
   emit(v,U);
   if(tick)emit(r,0,true,h2*g);
  }
 }
};
int main(){
 int p,n,q,rows;
 double e;
 while(scanf("%d%d%d%lf%d",&p,&n,&q,&e,&rows)==5){
  Model sys(p,n,q);
  for(int i=0;i<rows;i++){
   int a,b;if(scanf("%d%d",&a,&b)!=2)return 1;
   sys.run(a,b,e,.001);
  }
  fflush(stdout);
 }
}
