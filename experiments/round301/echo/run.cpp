#include <algorithm>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <numeric>
#include <vector>
#include <random>
#include <map>
using namespace std;
using V=vector<double>;using P=vector<int>;
mt19937 gen(301);
struct Edge{int j;double w;P p;};
int main(){
 cout<<setprecision(17);
 for(int m:{5,6,9,12,15,21,27})for(int q=0;q<2*m;q++){
 int N=5*m;
 auto id=[&](int x,int y){return ((x+N)%N)*N+(y+N)%N;};
 int o=0,t=id(1,1);
 P I(m);iota(I.begin(),I.end(),0);
 vector<P> frames(N*N,I);
 for(auto&z:frames)shuffle(z.begin(),z.end(),gen);
 // An arbitrary permutation per positive unit edge, or affine shifts in the hidden frame.
 map<pair<int,int>,P> cache;
 auto walk=[&](int x,int y,int a,int b){
  int h=id(x,y);P p=I;
  for(int l=0;l<abs(a)+abs(b);l++){
   int j=id(x+(a>0)-(a<0),y+(b>0)-(b<0));
   int s=(a+b>0?h:j),r=(a+b>0?j:h);
   if(!cache.count({s,r})){
    P raw=I,z=I;
    if(q>=m)shuffle(raw.begin(),raw.end(),gen);
    else if(b)for(int&k:raw)k=(k+q*(s/N))%m;
    for(int k:I)z[frames[s][k]]=frames[r][raw[k]];
    cache[{s,r}]=z; for(int k:I)raw[z[k]]=k; cache[{r,s}]=raw;
   }
   for(int&k:p)k=cache.at({h,j})[k];
   h=j;x=h/N;y=h%N;
  }
  return p;
 };
 auto A=walk(0,0,1,0),B=walk(0,0,0,1),C=walk(1,0,0,1),D=walk(0,1,1,0);
 P inv(m),truth(m);for(int i:I)inv[C[A[i]]]=i;for(int i:I)truth[i]=inv[D[B[i]]];
 for(int n:{1,4,16}){
 double k=.20890894205034952/n/n,J=1+.20890894205034952-k,den=12*(k+J),g=.032;
 auto edges=[&](int i){
  vector<Edge> E;
  for(int r:{1,-1,m,-m})for(int a:{0,1}){
   int x=i/N,y=i%N,dx=a*r,dy=r-dx;
   E.push_back({id(x+dx,y+dy),abs(r)==1?k:J,walk(x,y,dx,dy)});
  }return E;
 };
 // R at tick zero. Its value depends only on the squared norm .02.
 V R(N*N),base(N*N),S(N*N);
 for(auto e:edges(o)){R[o]+=g*.01*e.w/m;R[e.j]+=g*.01*e.w/m;}
 auto filter=[&](int i,const V& x){
  double sum=0;
  for(int r:{1,-1,m,-m})for(int a:{0,1})
   sum+=(abs(r)==1?k:J)*(x[i]-x[id(i/N+r*a,i%N+r*(1-a))]);
  return x[i]-sum/den;
 };
 for(int i=0;i<N*N;i++)base[i]=.04*filter(i,R);
 for(int i=0;i<N*N;i++){double v=filter(i,base);S[i]=v/sqrt(1+v*v);}
 auto E=edges(t); vector<vector<Edge>> EE;
 for(auto e:E)EE.push_back(edges(e.j));
 double gain=uniform_real_distribution<double>(.2,4)(gen);
 cout<<m<<' '<<q<<' '<<n<<' '<<gain;
 for(int i:truth)cout<<' '<<i;
 for(int a:I)for(int b:I)if(b>a){
  V x(m),y(m);x[a]=.1;x[b]=-.1;
  for(int l=0;l<int(E.size());l++){
   auto& e=E[l];V u(m,base[e.j]);
   for(auto& edge:EE[l])if(edge.j==o)
    for(int z:I)u[z]+=.04*edge.w*x[edge.p[z]];
   double mean=accumulate(u.begin(),u.end(),0.)/m;
   for(int z:I){
    double diff=base[t]-u[e.p[z]];
    double dc=mean-u[e.p[z]];
    y[z]+=.04*e.w*(-diff+g*(S[t]+S[e.j])*dc);
   }
  }
  // All omitted target terms are counter independent and disappear on subtraction.
  double mean=accumulate(y.begin(),y.end(),0.)/m,Y=0;
  for(double v:y)Y+=(v-mean)*(v-mean);
  cout<<' '<<gain*Y;
 }
 cout<<'\n';
 }
 }
}
