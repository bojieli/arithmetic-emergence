#include <iostream>
#include <vector>
#include <array>
#include <complex>
#include <iomanip>
#include <cmath>
#include <algorithm>
using namespace std;
using V=vector<double>;using Z=complex<double>;
constexpr double K0=.20890894205034952,C=12*(1+K0),A=84.79318771573914,B=35.209983648649875,pi=3.141592653589793;
int mod(int i,int n){return (i%n+n)%n;}
struct Graph{
 int X,Y,W,N;
 V u,p,w,S,b,G,H,D;
 vector<array<int,12>> adj;
 double eps,k,l;
 int idx(int x,int y,int t,int z){return ((mod(x,X)*Y+mod(y,Y))*W+mod(t,W))*9+mod(z,9);}
 Graph(int a,int c,int d):X(a),Y(c),W(d),N(X*Y*W*9),u(N),p(N),w(N),S(N),b(N),G(N),H(N),D(N),adj(N){
  for(int i=0;i<N;i++){
   int z=i%9,j=i/9,t=j%W,y=j/W%Y,x=j/W/Y,h=0;
   for(int r:{1,-1,5,-5}){
    adj[i][h++]=idx(x+r,y,t,z);adj[i][h++]=idx(x,y+r,t,z+r*x);adj[i][h++]=idx(x,y,t+r,z);
   }
  }
 }
 double L(const V& v,int i){
  auto a=adj[i];double s=0,t=0;
  for(int h=0;h<6;h++){s+=v[i]-v[a[h]];t+=v[i]-v[a[h+6]];}
  return k*s+l*t;
 }
 double avg(const V& v,int i){
  double s=0;for(int z=0;z<9;z++)s+=v[i+z];return s/9;
 }
 void neutral(const V& a,V& p){
  for(int i=0;i<N;i+=9){double x=avg(a,i);for(int z=0;z<9;z++)p[i+z]=x;}
 }
 double forces(){
  neutral(u,S);
  for(int i=0;i<N;i+=9){
   double d=L(S,i)/C,x=S[i]-d,h=1/sqrt(eps*eps+x*x);
   for(int j=i;j<i+9;j++){w[j]=u[j]-d;b[j]=x*h;D[j]=h*h*h*eps*eps;}
  }
  double sum=0;
  for(int i=0;i<N;i++){
   double m=0,f=0;
   for(int j=0;j<12;j++){
    int a=adj[i][j];double wt=j<6?k:l,d=w[i]-w[a];
    m+=wt*d*d;f+=wt*d*(b[i]+b[a]);
   }
   D[i]*=.5*m;sum+=D[i];G[i]=D[i]+f;
  }
  neutral(G,H);
  for(int i=0;i<N;i+=9){
   double q=L(H,i)/C-avg(D,i);
   for(int j=i;j<i+9;j++)G[j]-=q+D[j];
  }
  return sum/N;
 }
 Z bin(int h){
  Z z=0;
  for(int j=0;j<W;j++){
   double v=0;
   for(int a=0;a<X*Y;a++)for(int i=0;i<9;i++)v+=u[9*(a*W+j)+i];
   z+=v*polar(1.,-2*pi*j*h/W);
  }
  return z/double(N);
 }
 void run(int id,int T,double g,double E,double amp,int r,bool full,double re,double im,const V&cell){
  eps=E;k=K0*eps*eps;l=1+K0-k;
  V mask(N),other(N);
  double peak=0;
  for(int i=0;i<N;i++){
   int z=i%9,j=i/9,t=j%W,y=j/W%Y,x=j/W/Y;
   if(W==1){
    mask[i]=cell[x]*cos(2*pi*r*z/9);other[i]=-cell[x]*sin(2*pi*r*z/9);
    u[i]=amp*eps*eps*mask[i];p[i]=amp*eps*eps*(re*mask[i]+im*other[i]);
   }else{
    u[i]=p[i]=0;
    if(y==8&&x%9==2)u[i]=amp*((z==0)-(full?0.:1./9))*cos(2*pi*4*t/W);
    if(y==18)u[i]=amp*cos(2*pi*(5.*t/W+4.*z/9));
    mask[i]=cos(2*pi*(5.*t/W+4.*z/9));other[i]=-sin(2*pi*(5.*t/W+4.*z/9));
   }
   peak=max({peak,abs(u[i]),abs(p[i])});
  }
  double t=.04*(-.8+.2*log(A)),e[]={2/(2+t),2*(1+t)/(2+t),2*(1+t)/(2+t),2/(2+t)};
  double drive=0,err=0,wp=0;
  Z z1=0,z9=0;
  int j;
  for(j=0;j<T&&peak<=1;j++){
   double f=-.8+.2*log(j%4==1||j%4==2?B:A);
   double m=forces();drive+=e[j%4]*m;
   double old=0,now=0,next=0;
   for(int i=0;i<N;i++){
    old+=p[i];now+=u[i];
    p[i]=2*u[i]-p[i]+.04*(f*u[i]-L(u,i)+g*G[i]);
    next+=p[i];peak=max(peak,abs(p[i]));
   }
   err=max(err,abs(((next-2*now+old)/.04-f*now)/N-g*m));
   wp=(e[j%4]*next-e[(j+1)%4]*now)/(.04*N);
   swap(u,p);
   if(W!=1&&j==1){z1=bin(1);z9=bin(9);}
  }
  double x=0,variance=0,norm=0;
  Z v=0;
  for(int i=0;i<N;i+=9){
   double mean=(avg(u,i)+avg(p,i))/(2*eps*e[0]);
   x+=mean;variance+=mean*mean;
  }
  x*=9./N;variance=variance*9/N-x*x;
  for(int i=0;i<N;i++){v+=u[i]*Z(mask[i],other[i]);norm+=mask[i]*mask[i];}
  v/=norm;
  cout<<id<<" "<<g<<" "<<j<<" "<<peak<<" "<<x<<" "<<sqrt(max(0.,variance))<<" "<<drive<<" "<<wp<<" "<<err<<" "<<v.real()<<" "<<v.imag()<<" "<<z1.real()<<" "<<z1.imag()<<" "<<z9.real()<<" "<<z9.imag()<<"\n";
 }
};
int main(){
 cout<<setprecision(17);
 Graph cell(9,1,1),arith(18,40,80);
 int id,T,r,full;double eps,amp,re,im;
 V a(9);
 while(cin>>id>>T>>eps>>amp>>r>>full>>re>>im){
  for(auto& x:a)cin>>x;
  for(double g:{0.,.001,-.001})(r?cell:arith).run(id,T,g,eps,amp,r,full,re,im,a);
  cout.flush();
 }
}
