#include <complex>
#include <iostream>
#include <iomanip>
#include <vector>
#include <array>
#include <cmath>
using namespace std;
using Z=complex<double>;
constexpr double A=84.79318771573914,K=.20890894205034952;
template<class T>using Field=array<T,400>;
int key(int s,int x,int d){return 200*s+40*((x+5)%5)+(d+80)%40;}
Field<array<int,12>> neighbor;
void init(){
 for(int s=0;s<2;s++)for(int x=0;x<5;x++)for(int d=0;d<40;d++){
  auto&a=neighbor[key(s,x,d)];
  int k=0;
  for(int j:{1,-1,5,-5}){
   a[k++]=key(1-s,x+j,d);
   a[k++]=key(1-s,x,d+8*x*j%40);
   a[k++]=key(1-s,x,d+j);
  }
 }
}
void step(const Field<double>&u,Field<double>&p){
 for(int i=0;i<400;i++){
  double v=u[i],acc=v*(-1+.2*log(abs(v)));
  for(int j=0;j<12;j+=3){
   auto&ix=neighbor[i];
   acc+=(j<6?K:1.)*(u[ix[j]]+u[ix[j+1]]+u[ix[j+2]]-3*v);
  }
  p[i]=2*v-p[i]+.04*acc;
 }
}
double weight(const Field<Z>&u){
 double total=0;
 for(int s=0;s<2;s++)for(int x=0;x<5;x++)for(int w=0;w<8;w++){
  Z avg=0;
  for(int z=0;z<5;z++)avg+=u[key(s,x,w+8*z)]/5.;
  for(int z=0;z<5;z++)total+=norm(u[key(s,x,w+8*z)]-avg);
 }
 return total;
}
int main(){
 init();cout<<setprecision(17);
 int amp;double k,prevR,prevI,cell[5];
 while(cin>>amp>>k>>prevR>>prevI){
  for(auto&v:cell)cin>>v;
  Field<Z> du,dp,phase;
  Field<double> u,p,plus0,plus1,minus0,minus1;
  const double eps=1e-5,pi=acos(-1.);
  bool fd=k==0&&(amp==10||amp==60);
  int n=0;
  for(int j:{1,-1,5,-5})phase[n++]=polar(1.,.2*k*j);
  for(int i=0;i<400;i++){
   int sign=i<200?1:-1;
   double a=sign*cell[i/40%5],r=2*pi*(i%40)/40.;
   du[i]=a*cos(r);dp[i]=a*(prevR*cos(r)-prevI*sin(r));
   u[i]=sign*A+amp*du[i].real();p[i]=sign*A+amp*dp[i].real();
   plus0[i]=u[i]+eps*du[i].real();plus1[i]=p[i]+eps*dp[i].real();
   minus0[i]=u[i]-eps*du[i].real();minus1[i]=p[i]-eps*dp[i].real();
  }
  double norm0=weight(du);
  for(int t=0;t<=4096;t++){
   if(!(t%8)){
    double check=0;
    if(fd){
     Field<Z> other;
     for(int i=0;i<400;i++)other[i]=(plus0[i]-minus0[i])/(2*eps);
     check=sqrt(weight(other)/norm0);
    }
    cout<<amp<<" "<<k<<" "<<t<<" "<<sqrt(weight(du)/norm0)<<" "<<check<<"\n";
   }
   if(t==4096)break;
   for(int i=0;i<400;i++){
    Z v=du[i],acc=v*(-.8+.2*log(abs(u[i])));
    for(int j=0;j<12;j+=3){
     auto&ix=neighbor[i];
     acc+=(j<6?K:1.)*(du[ix[j]]+phase[j/3]*du[ix[j+1]]+du[ix[j+2]]-3.*v);
    }
    dp[i]=2.*v-dp[i]+.04*acc;
   }
   dp.swap(du);step(u,p);p.swap(u);
   if(fd){step(plus0,plus1);plus0.swap(plus1);step(minus0,minus1);minus0.swap(minus1);}
  }
 }
}
