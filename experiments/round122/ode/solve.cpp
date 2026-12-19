#include <array>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <complex>
using namespace std;
constexpr int N=625;
using V=array<double,N>;using Z=complex<double>;
constexpr double K=.20890894205034952,C=12*(1+K),A=84.79318771573914,tau=6.283185307179586476925;
const double r=1+.04*(.2*log(A)-.8),g[]={1,r,r,1},H=pow((1+1/r)/2,2);
int id(int x,int y,int w,int z){return ((x%5*5+y%5)*5+w%5)*5+(z+5)%5;}
struct Tile{
 array<array<int,3>,N> edge;
 V initial{};
 array<Z,5> weights;
 double gamma;
 Tile(int a,int b,int twist,double strength):gamma(strength){
  for(int i=0;i<5;i++)weights[i]=polar(2./N,-tau*i/5);
  for(int i=0;i<N;i++){
   int x=i/125,y=i/25%5,w=i/5%5,z=i%5;
   edge[i]={id(x+1,y,w,z),id(x,y+1,w,z+twist*x),id(x,y,w+1,z)};
   initial[i]=.1*((x==a&&y==0)*cos(tau*z/5)+(y==b)*cos(tau*((z+w)%5)/5));
  }
 }
 Z signal(const V& x){
  long double a=0,b=0;
  for(int i=0;i<N;i+=5){
   long double z=0;for(int j=i;j<i+5;j++)z+=x[j];
   a+=z*weights[i/5%5].real();b+=z*weights[i/5%5].imag();
  }
  return Z(a,b);
 }
 static double mean(const V& x,int i){return .2*(x[i]+x[i+1]+x[i+2]+x[i+3]+x[i+4]);}
 void filter(const V& x,V& diff,double eps2){
  for(int i=0;i<N;i+=5){
   double u=mean(x,i);
   for(int j=i;j<i+5;j++)diff[j]=u;
  }
  V d{};
  for(int i=0;i<N;i+=5)for(int j:edge[i]){
   int v=j-j%5;
   double s=eps2*K/C*(diff[i]-diff[v]);d[i]+=s;d[v]-=s;
  }
  for(int i=0;i<N;i+=5)for(int j=i;j<i+5;j++)diff[j]=d[i];
 }
 // force scaled by g^2, evaluated on undirected edges exactly once
 V drift(const V& x,double h,double eps2){
  V grad{},M{},z{},w,B,t,corr{};
  if(eps2)filter(x,corr,eps2);
  for(int i=0;i<N;i+=5){
   double s=h*(mean(x,i)-corr[i]),f=1/sqrt(1+s*s);
   for(int j=i;j<i+5;j++)B[j]=s*f,t[j]=h*f*f*f,w[j]=x[j]-corr[j];
  }
  for(int i=0;i<N;i++)for(int j:edge[i]){
   double a=x[j]-x[i],u=w[i]-w[j],b=(B[i]+B[j])*u;
   grad[i]+=a;grad[j]-=a;
   M[i]+=.5*u*u;M[j]+=.5*u*u;
   z[i]+=b;z[j]-=b;
  }
  for(int i=0;i<N;i+=5){
   double y=t[i]*mean(M,i);
   for(int j=i;j<i+5;j++)z[j]+=y;
  }
  if(eps2)filter(z,corr,eps2);
  for(int i=0;i<N;i++)grad[i]=K*h*h*(grad[i]+gamma*(z[i]-corr[i]));
  return grad;
 }
 V ode(const V& x){
  V u=drift(x,1,0),v=drift(x,r,0);
  for(int i=0;i<N;i++)u[i]=.5*H*(u[i]+v[i]);
  return u;
 }
 void rk(int n){
  V x=initial,v{};
  double dt=.2/n;
  auto add=[&](V y,const V& k,double q){
   for(int i=0;i<N;i++)y[i]+=dt*q*k[i];
   return y;
  };
  for(int j=1;j<=16*n;j++){
   V f=ode(x),v2=add(v,f,.5),f2=ode(add(x,v,.5)),v3=add(v,f2,.5),
     f3=ode(add(x,v2,.5)),v4=add(v,f3,1.),f4=ode(add(x,v3,1.));
   for(int i=0;i<N;i++){
    x[i]+=dt/6*(v[i]+2*v2[i]+2*v3[i]+v4[i]);
    v[i]+=dt/6*(f[i]+2*f2[i]+2*f3[i]+f4[i]);
   }
   if(j%n==0){
    Z a=signal(x),b=signal(v);
    cout<<j/n<<" "<<a.real()<<" "<<a.imag()<<" "<<b.real()<<" "<<b.imag()<<"\n";
   }
  }
 }
 void micro(int n){
  V x=initial,p{};
  double eps=1./n,dt=.2/n;
  for(int j=0;j<16*n;j++){
   V y=drift(x,g[j%4],eps*eps);
   double h=dt/(g[j%4]*g[(j+1)%4]);
   for(int i=0;i<N;i++){
    p[i]+=dt*y[i];x[i]+=h*p[i];
   }
   if((j+1)%n==0){
    Z a=signal(x)*g[(j+1)%4],b=signal(p);
    cout<<(j+1)/n<<" "<<a.real()<<" "<<a.imag()<<" "<<b.real()<<" "<<b.imag()<<"\n";
   }
  }
 }
};
int main(){
 int i,a,b,q,n,method;double gamma;
 cout<<setprecision(17);
 while(cin>>i>>a>>b>>q>>gamma>>n>>method){
  Tile t(a,b,q,gamma);
  if(method)t.micro(n);else t.rk(n);
 }
}
