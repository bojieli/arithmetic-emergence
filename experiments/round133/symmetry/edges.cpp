#include <algorithm>
#include <vector>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
using namespace std;
using V=array<double,4>;
using H=array<array<double,4>,4>;
using Coord=array<int,5>;
const V h={.2,1,1,1},signs={-1,1,1,1};
int mod(int a,int n){return (a%n+n)%n;}
double dot(const V& x,const V& y){double s=0;for(int i=0;i<4;i++)s+=signs[i]*x[i]*y[i];return s;}
struct Grid{
 int m,q,X,Y,W,N,T;
 vector<V> u,avg,e;
 vector<H> p,minus,raw,center;
 Grid(int M,int twist):m(M),q(twist),X(m==5?10:25),Y(X),W(8),N(X*Y*W*4),T(4),
  u(m*N),avg(N),e(N),p(N),minus(N),raw(N),center(N){}
 int idx(Coord a){return (((a[0]*X+a[1])*Y+a[2])*W+a[3])*m+a[4];}
 Coord coords(int n,int z=0){return {n/W/Y/X,n/W/Y%X,n/W%Y,n%W,z};}
 Coord move(Coord a,int i,int step=1){
  if(i==2)a[4]=mod(a[4]+step*q*a[1],m);
  a[i]=mod(a[i]+step,i==0?T:i==1?X:i==2?Y:W);
  return a;
 }
 int shift(int n,int i,int step=1){return idx(move(coords(n),i,step))/m;}
 Coord R(Coord a){return {a[0],mod(-a[2],X),a[1],a[3],mod(a[4]-q*a[1]*a[2],m)};}
 Coord S(Coord a){return {a[0],mod(-a[1],X),a[2],a[3],mod(-a[4],m)};}
 double diff(Coord a,Coord b,V sep){
  V left=sep,right=sep;
  for(int j=0;j<4;j++){
   double t=.125*(u[idx(b)][j]-u[idx(a)][j]);
   left[j]+=t;right[j]-=t;
  }
  return (dot(left,left)-dot(right,right))/.25;
 }
 double length(Coord a,int i,int step=1){
  V sep={};sep[i]=step*h[i];
  return diff(a,move(a,i,step),sep);
 }
 double curlcurl(const vector<H>&v){
  double err=0;
  for(int n=0;n<N;n++){
   auto value=[&](int a,int i,int j){return v[i==j?shift(a,i):a][i][j];};
   auto d=[&](int i,int j,int a,int b){
    int x=shift(n,a),y=shift(n,b);
    return (value(shift(x,b),i,j)-value(x,i,j)-value(y,i,j)+value(n,i,j))/(h[a]*h[b]);
   };
   for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int k=0;k<4;k++)for(int l=k+1;l<4;l++){
    double r=d(j,l,i,k)+d(i,k,j,l)-d(j,k,i,l)-d(i,l,j,k);
    err=max(err,abs(r));
   }
  }
  return err;
 }
 double height(double scale){
  // A fifth, positive embedding coordinate. Centered map from the two diagonals.
  vector<H> field(N);
  auto f=[&](int n){
   auto x=coords(n);
   return scale*sin(2*acos(-1.)*x[1]/X)*sin(2*acos(-1.)*x[2]/Y);
  };
  auto interval=[&](int a,int b){double z=f(a)-f(b);return z*z;};
  for(int n=0;n<N;n++)for(int i=0;i<4;i++){
   int x=shift(n,i);
   field[n][i][i]=(interval(n,x)+interval(n,shift(n,i,-1)))/(2*h[i]*h[i]);
   for(int j=i+1;j<4;j++){
    int y=shift(n,j);
    field[n][i][j]=field[n][j][i]=(interval(n,shift(x,j))-interval(x,y))/(4*h[i]*h[j]);
   }
  }
  return curlcurl(field);
 }
 void run(int pattern){
  uint32_t seed=531;
  auto random=[&](){seed=seed*1664525u+1013904223u;return seed/4294967296.-.5;};
  for(int n=0;n<N;n++){
   auto b=coords(n);
   for(int z=0;z<m;z++)for(int i=0;i<4;i++){
    double t=pattern?sin(2*acos(-1.)*(double(b[1])/X+double(b[2])/Y+double(b[3])/W+.25*b[0]+.137*i)):random();
    u[m*n+z][i]=t;avg[n][i]+=t*signs[i]/m;
   }
  }
  double fifth=0,split=0,mean_split=0;
  long long loops=0,order=0;
  for(int n=0;n<N;n++)for(int z=0;z<m;z++){
   Coord a=coords(n,z);
   for(int j=1;j<=3;j++)for(int l:{1,-1,5,-5}){
    auto r=move(a,j,l);
    if(R(r)!=move(R(a),j==1?2:j==2?1:3,j==2?-l:l))exit(2);
    if(S(r)!=move(S(a),j,j==1?-l:l))exit(3);
   }
   for(int i=0;i<4;i++){
    e[n][i]+=length(a,i)/m;
    if(i){
     double t=length(a,i,5);
     for(int j=0;j<5;j++)t-=5*length(move(a,i,j),i);
     fifth=max(fifth,abs(t));
    }
    for(int j=i+1;j<4;j++){
     V sep={};sep[i]=h[i];sep[j]=h[j];
     auto x=move(a,i),y=move(a,j),xy=move(x,j),yx=move(y,i);
     double l=diff(a,xy,sep),r=diff(a,yx,sep);
     split=max(split,abs(l-r));
     if(xy!=yx)order++;
     p[n][i][j]+=l/m;p[n][j][i]+=r/m;
     sep[j]=-sep[j];
     minus[n][i][j]+=diff(y,x,sep)/m;
    }
   }
   auto square=move(move(move(move(a,1),2),1,-1),2,-1);
   a[4]=mod(z+q,m);
   if(square!=a)exit(4);
   loops++;
  }
  double gauge=0,opposite=0,parallelogram=0;
  for(int n=0;n<N;n++){
   for(int i=0;i<4;i++){
    int l=shift(n,i,-1),x=shift(n,i);
    raw[n][i][i]=e[n][i]/(h[i]*h[i]);
    center[n][i][i]=(e[n][i]+e[l][i])/(2*h[i]*h[i]);
    gauge=max(gauge,abs(raw[n][i][i]-2*(avg[x][i]-avg[n][i])/h[i]));
    opposite=max(opposite,abs(center[n][i][i]-(avg[x][i]-avg[l][i])/h[i]));
    for(int j=i+1;j<4;j++){
     int y=shift(n,j),v=shift(x,j);
     mean_split=max(mean_split,abs(p[n][i][j]-p[n][j][i]));
     double plus=p[n][i][j],sub=minus[n][i][j];
     raw[n][i][j]=raw[n][j][i]=(plus-e[n][i]-e[n][j])/(2*h[i]*h[j]);
     center[n][i][j]=center[n][j][i]=(plus-sub)/(4*h[i]*h[j]);
     gauge=max(gauge,abs(raw[n][i][j]-(avg[v][i]-avg[x][i])/h[j]-(avg[v][j]-avg[y][j])/h[i]));
     opposite=max(opposite,abs(center[n][i][j]-(avg[v][i]+avg[y][i]-avg[n][i]-avg[x][i])/(2*h[j])-(avg[v][j]+avg[x][j]-avg[n][j]-avg[y][j])/(2*h[i])));
     parallelogram=max(parallelogram,abs(plus+sub-e[n][i]-e[y][i]-e[n][j]-e[x][j]));
    }
   }
  }
  double a=curlcurl(raw),b=curlcurl(center),height1=height(.2),height2=height(.1);
  for(int n=0;n<N;n++)raw[n][1][2]=raw[n][2][1]=raw[n][2][1]+sin(2*acos(-1.)*coords(n)[3]/W);
  double shear=curlcurl(raw);
  printf("%d %d %d %lld %lld %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g\n",
       m,q,pattern,loops,order,split,mean_split,fifth,parallelogram,gauge,opposite,a,b,height1,height2,shear);
 }
};
int main(){
 for(int m:{5,25})for(int q:{0,1,-1})for(int p:{0,1})Grid(m,q).run(p);
}
