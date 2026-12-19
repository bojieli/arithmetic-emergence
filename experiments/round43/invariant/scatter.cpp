#include <vector>
#include <cmath>
#include <complex>
#include <array>
#include <algorithm>
#include <iostream>
#include <iomanip>
using namespace std;
const double pi=acos(-1.),dt=.2,B=2*pi/5,v=.4,g=1/sqrt(1-v*v),a=.1,b=sqrt(a*a+B*B/4),F=sqrt(1+2*b+a);
double force(double x){return x?x*(.1*log(x*x)-1.3):0.;}
double osc(double t){
 int n=ceil(abs(t)*256)+1;
 double h=t/n,u=1.,p=0.;
 for(int i=0;i<n;i++){
  double k=force(u),l=force(u+h*p/2),m=force(u+h*(p+h*k/2)/2),q=force(u+h*(p+h*l/2));
  u+=h*(p+h*(k+l+m)/6);p+=h*(k+2*l+2*m+q)/6;
 }
 return u;
}
double R(double u){return u==0?0.:.004*u*log(u*u);}
int main(){
 int m,L,k,unit,shift,scramble,t0,src,T;
 double eps,P;
 cout<<setprecision(17);
 while(cin>>m>>L>>k>>unit>>shift>>scramble>>eps>>t0>>src>>P>>T){
  int N=m*m*L*5;
  auto idx=[&](int x,int y,int w,int z){return ((((x+m)%m)*m+(y+m)%m)*L+(w+L)%L)*5+(z+500)%5;};
  vector<array<int,6>> G(N);
  vector<double> U(N),old(N),Y(N),on,prior,next(N);
  vector<double> clock(2*L);
  for(int w=0;w<L;w++)for(int h=0;h<=1;h++)clock[2*w+h]=osc(g*(-dt*h-v*remainder(w,L)));
  auto gauge=[&](int i,int j,int w){return (shift+scramble*(i*j+2*j+w%L))%5;};
  auto law=[&](int i,int j){return k==0?int(j==m/2-1):k==9?i*i%5:(k*i)%5;};
  for(int i=0;i<m;i++)for(int j=0;j<m;j++)for(int w=0;w<L;w++)for(int z=0;z<5;z++){
   int I=idx(i,j,w,z);
   auto target=[&](int x,int y,int t,int dz){
    x=(x+m)%m;y=(y+m)%m;t=(t+L)%L;
    return idx(x,y,t,z+dz+gauge(x,y,t)-gauge(i,j,w));
   };
   G[I]={target(i+1,j,w,0),target(i-1,j,w,0),target(i,j+1,w,law(i,j)),target(i,j-1,w,-law(i,(j+m-1)%m)),target(i,j,w+1,0),target(i,j,w-1,0)};
   int zz=(unit*(z-gauge(i,j,w))+500)%5;
   double x=remainder(i,m),y=remainder(j,m),q=remainder(w,L);
   auto launch=[&](int r){
    double t=-r*dt,d=g*(q-v*t),u=x*x+y*y;
    return exp(-.5*a*(u+d*d))*clock[2*w+r]+eps*exp(-.5*(b*u+a*d*d))*cos(F*g*(t-v*q)-.5*B*x*y+B*zz);
   };
   U[I]=launch(0);old[I]=launch(1);
  }
  auto advance=[&](vector<double>&u,vector<double>&p,vector<double>&f){
   for(int i=0;i<N;i++){
    auto e=G[i];
    double nb=u[e[0]]+u[e[1]]+u[e[2]]+u[e[3]]+u[e[4]]+u[e[5]];
    f[i]=1.72*u[i]-p[i]+.04*nb+R(u[i]);
   }
  };
  auto mean=[&](const vector<double>&u,int i){
   long double ans=0;for(int j=0;j<5;j++)ans+=u[i+j];return double(ans/5);
  };
  for(int t=0;t<=T;t++){
   if(t==t0){
    on=U;prior=old;
    for(int z=0;z<5;z++)on[idx(0,0,src,z)]+=P;
   }
   advance(U,old,Y);
   if(t>=t0)advance(on,prior,next);
   if(t==t0+1){
    double total=0,pos=0,C=0;
    for(int i=0;i<N;i+=5){
     double u=mean(U,i),p=mean(old,i),y=mean(Y,i);
     double x=remainder(i/(5*L*m),m),z=remainder((i/(5*L))%m,m),q=remainder((i/5)%L,L);
     for(int j=i;j<i+5;j++){
      double w=pow(U[j]-u,2)+pow((Y[j]-old[j]-y+p)/.4,2);
      total+=w;pos+=q*w;
      if(x*x+z*z+pow(q-src-1,2)<=25)C+=w;
     }
    }
    cout<<"core "<<(total>1.e-18?pos/total:0.)<<" "<<(total>1.e-18?C/total:0.)<<" "<<total<<"\n";
   }
   if(t>=t0){
    int i=idx(0,0,src+2,0);
    double m0=mean(U,i),m1=mean(on,i);
    int p=min(2,t-t0),j=idx(0,0,src+p,0);
    double D=P*pow(.04,p),r=0.,u=mean(U,j);
    for(int l=j;l<j+5;l++)r+=(R(U[l]+D)-R(U[l]))/5;
    cout<<t<<" "<<m0<<" "<<m1-m0<<" "<<mean(U,j)<<" "<<r<<" "<<R(u+D)-R(u)<<"\n";
    on.swap(prior);on.swap(next);
   }
   U.swap(old);U.swap(Y);
  }
 }
}
