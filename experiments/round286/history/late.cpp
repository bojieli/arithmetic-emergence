#include <algorithm>
#include <array>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Buffer=vector<double>;
constexpr double K=.20890894205034952,H=1.,C=12*(1+K),A=.05;
struct Site{int x[2],w[2],anc[2],longer[2];double V;};
struct State{
 Buffer n,p,u,v,D,B,I,F;
 State(int L,int d,int sign):n(5*L),p(n),u(n),v(n),D(n),B(n),I(n),F(n){
  for(int i=0;i<5;i++){u[i]=v[i]=A;u[d*5+i]=v[d*5+i]=sign*A;}
 }
 void step(int t,double gamma,const vector<Site>&G){
  double f=-.8+.2*log(t%4==1||t%4==2?35.209983648649875:84.79318771573914);
  auto lap=[&](Buffer&a,int i){
   auto&q=G[i];
   return K*(4*a[i]-a[q.x[0]]-a[q.x[1]]-a[q.w[0]]-a[q.w[1]])+H*(2*a[i]-a[q.longer[0]]-a[q.longer[1]]);
  };
  for(int i=0;i<n.size();i++){
   D[i]=n[i]-lap(n,i)/C;
   I[i]=1./sqrt(1+D[i]*D[i]);B[i]=D[i]*I[i];
  }
  for(int i=0;i<n.size();i++){
   auto&q=G[i];
   double E=.5*q.V*u[i]*u[i],F0=0.,Fc=2*B[i]*q.V*u[i],Q=I[i]*I[i]*I[i];
   auto term=[&](int j,double a,double b){
    double dc=u[i]-u[j],ds=D[i]-D[j];
    E+=.25*b*dc*dc;
    Fc+=b*(B[i]+B[j])*dc;
    F0+=a*((B[i]+B[j])*ds+.5*Q*ds*ds);
   };
   for(int k=0;k<2;k++){
    term(q.x[k],K,K);term(q.w[k],K,.8*K);term(q.anc[k],0.,.2*K);term(q.longer[k],H,0.);
   }
   F[i]=gamma*(F0+Q*E)-pow(D[i],5);
   v[i]=2*u[i]-v[i]+.04*((f-q.V)*u[i]-lap(u,i)+gamma*Fc);
  }
  for(int i=0;i<n.size();i++)p[i]=2*n[i]-p[i]+.04*(f*n[i]-lap(n,i)+F[i]-lap(F,i)/C);
  n.swap(p);u.swap(v);
 }
};
void run(int N,int mag,int gap,int scale,int test){
 int L=scale*(25*N+15),distance=10*N+gap;
 vector<Site> G(5*L);
 for(int i=0;i<5*L;i++){
  int x=i%5;auto&q=G[i];
  q.V=mag?2*K*(1-cos(2*M_PI*x/5)):0.;
  for(int k=0;k<2;k++){
   int j=2*k-1;
   q.x[k]=i-x+(x+5+j)%5;q.w[k]=(i+5*j+5*L)%(5*L);
   q.anc[k]=(i+20*j+5*L)%(5*L);q.longer[k]=(i+25*j+5*L)%(5*L);
  }
 }
 State a(L,distance,1),b(L,distance,test==2?1:-1);
 for(int t=1;t<=20*N+40;t++){
  a.step(t-1,test==1?0.:.032,G);b.step(t-1,test==1?0.:.032,G);
  double diff=0.,peak=0.;int arg=0;
  for(int i=0;i<5*L;i++){
   double delta=abs(a.n[i]-b.n[i]);
   if(!isfinite(delta))abort();
   if(delta>diff){diff=delta;arg=i;}
   peak=max(peak,max(abs(a.n[i]),abs(b.n[i])));
  }
  if((t<=N||test)&&diff!=0.)abort();
  printf("%d %d %d %d %d %d %.17g %.17g %d\n",N,mag,gap,scale,test,t,diff,peak,arg);
 }
}
int main(){
 for(int N:{1,4,8,16,32})for(int m:{0,1})for(int g:{1,4}){
  run(N,m,g,1,0);
  if(N==1||N==32)run(N,m,g,2,0);
  if(N==4||N==32)for(int i:{1,2})run(N,m,g,1,i);
 }
}
