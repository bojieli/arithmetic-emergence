// Exact R107 and R109 updates. Explicit fifth powers including their z shifts.
#include <array>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cmath>
using namespace std;
using Field=vector<double>;
constexpr double K=.20890894205034952,C=12*(1+K),U0=84.79318771573914,dt2=.04,G=.001;
double f(double x){return x*(.1*log(max(x*x,1e-100))-1);}
double diff(double u,double v){
 if(!v)return 0;
 if(abs(v)>.5*abs(u))return f(u+v)-f(u);
 return (.2*log(abs(u))-1)*v+.2*(u+v)*log1p(v/u);
}
int mod(int a,int n){int u=a%n;return u<0?u+n:u;}
struct Model{
 int P,X,Y,W,N,V,q;
 vector<array<int,12>> adj;
 Field w,S,Lw,F,p,r,pred;
 Model(int counters,int samples,int twist):P(counters),X(2*P),Y(P==5?100:20),W(samples),N(P==5?5*W:W),V(X*Y*P*N),q(twist),
 adj(V),w(V),S(V),Lw(V),F(V),p(V),r(V),pred(V){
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
 void extra(const Field&v,bool sat,bool record=false){
  mean(v,p);
  for(int i=0;i<V;i++){
   w[i]=v[i]-p[i];
   S[i]=p[i]-lap(p,i)/C;
  }
  for(int i=0;i<V;i++){
   Lw[i]=lap(w,i);double m=0;
   for(int k=0;k<12;k++){double dx=w[i]-w[adj[i][k]];m+=(k<6?K:1)*dx*dx;}
   r[i]=.5*m;
  }
  mean(r,p);
  for(int i=0;i<V;i++){
   double s=S[i];
   if(record)pred[i]=expm1(-1.5*log1p(s*s))*p[i];
   if(sat){double d=1/sqrt(1+s*s);S[i]*=d;p[i]*=d*d*d;}
   F[i]=S[i]*w[i];
  }
  for(int i=0;i<V;i++)r[i]=p[i]-lap(p,i)/C+S[i]*Lw[i]+lap(F,i)-w[i]*lap(S,i);
 }
 void launch(Field&v,int a,int b,double e){
  double tau=2*acos(-1.);
  int ds[5]={10,6,2,-2,-6};
  for(int x=0;x<X;x++)for(int z=0;z<P;z++)for(int i=0;i<N;i++){
   if(P==5){
    if(x%5==a)v[idx(x,12,z,i)]=e*cos(tau*((4*i+z*W)%N)/N);
    if(b>=0)v[idx(x,12+ds[b],z,i)]=e*cos(tau*((3*i+2*z*W)%N)/N);
   }else{
    if(x%P==a)v[idx(x,8,z,i)]=e*((z==0)-1./P)*cos(tau*((4*i)%N)/N);
    if(b>=0)v[idx(x,10,z,i)]=e*cos(tau*((5*i*P+b*z*N)%(P*N))/(N*P));
   }
  }
 }
 void emit(const Field&v,bool unfiltered=false,bool plane=false){
  vector<double> profile(W);
  for(int h=0;h<V;h+=N){
   if(plane&&(h/N/P)%Y!=10)continue;
   for(int n=0;n<W;n++){
    if(P==5||unfiltered)profile[n]+=v[h+n];
    else{
     int i=(n+N/4)%N,j=(n+N/5)%N,l=(i+N/5)%N;
     profile[n]+=(v[h+n]-v[h+i])-(v[h+j]-v[h+l]);
    }
   }
  }
  for(double &x:profile)x*=10./P;
  fwrite(profile.data(),sizeof(double),W,stdout);
 }
 void run(int a,int b,double e,bool sat,int T){
  Field v(V),past(V);
  launch(v,a,b,e);
  double V1=U0+dt2*(f(U0)-C*U0);
  double carrier[8]={U0,V1,-V1,-U0,-U0,-V1,V1,U0};
  if(T==2)emit(v);
  for(int tick=0;tick<T;tick++){
   extra(v,sat,T==2&&tick==1);
   double peak=0;
   for(int i=0;i<V;i++){
    int parity=(i/N/P/Y+i/N/P%Y+i%N)%2;
    double m=diff(parity?-carrier[tick%8]:carrier[tick%8],v[i]);
    if(T==2&&tick==1)F[i]=dt2*m;
    past[i]=2*v[i]-past[i]+dt2*(m-lap(v,i)+G*r[i]);
    peak=max(peak,abs(past[i]));
   }
   v.swap(past);
   if(T==2){
    emit(v);
    if(tick){emit(v,false,true);emit(F,false,true);emit(pred,true);}
   }else{
    fwrite(&peak,sizeof(double),1,stdout);
    if(peak>1e12){
     double zero=0;
     for(int u=tick+1;u<T;u++)fwrite(&zero,sizeof(double),1,stdout);
     return;
    }
   }
  }
 }
};
#ifndef CHECK
int main(){
 int p,n,q,rows;
 while(scanf("%d%d%d%d",&p,&n,&q,&rows)==4){
  Model sys(p,n,q);
  for(int i=0;i<rows;i++){
   int a,b,T;double e;
   if(scanf("%d%d%lf%d",&a,&b,&e,&T)!=4)return 1;
   for(int s:{0,1})sys.run(a,b,e,s,T);
  }
  fflush(stdout);
 }
}
#endif
