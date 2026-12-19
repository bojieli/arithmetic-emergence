#include <array>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;
const double K=.20890894205034952,b=1+.04*(.2*log(84.79318771573914)-.8),
 g[]={1,b,b,1},eta=pow((1+1/b)/2,2)*(1+b*b)/2,pi=acos(-1.);
struct Power { double q,B; };
Power one(double x){
 double A=1+b-x,D=1+1/b-x;
 double q=.5*x*(b+1/b-x)*(A*D+A+D);
 double u=1,p=0;
 for(int j=0;j<4;j++){
  p-=x*g[j]*g[j]*u;
  u+=p/(g[j]*g[(j+1)%4]);
 }
 double y=u-1+q;
 return {q,1+y*y/(q*(2-q))};
}
struct Observables {
 double box,zero,triangle,kick,gradient,blur;
};
Observables eval(double lambda,double gauss,int n){
 double h=.2/n;
 auto [q,B]=one(h*h*lambda);
 double v=q;
 for(int j=1;j<n/2;j*=2)v*=2*(2-v);
 double a=B/(lambda*lambda),rect=2*v*(2-v)*a;
 return {rect,2*v*v*a,16*v*v*a/(n*n*q),n*n*q*a,lambda*rect,rect*gauss};
}
struct Sum {
 double u=0,c=0;
 void add(double x){double z=x-c,y=u+z;c=(y-u)-z;u=y;}
};
struct Line{double lambda,G;};
struct Test {
 int D,n,L,N;
 vector<Line> table;
 array<Sum,6> sum{};
 long long count=0;
 Test(int D,int n,int L):D(D),n(n),L(L),N(5*n*L){
  double h=.2/n;
  for(int j=0;j<=N/2;j++){
   double y=4*pow(sin(pi*j/N),2),w=4*pow(sin(5*pi*j/N),2);
   table.push_back({3./D*(K*y+((1+K)*n*n-K)*w),exp(-.04*y/(h*h))});
  }
 }
 template<int d> void go(int first=0,int repeats=0,int order=0,double weight=1,double lam=0,double f=1){
  if constexpr(d>0){
   for(int j=first;j<=N/2;j++){
    int m=j==first?repeats+1:1;
    double mult=weight*(order+1)*(j&&2*j!=N?2:1)/m;
    go<d-1>(j,m,order+1,mult,lam+table[j].lambda,f*table[j].G);
   }
  }else{
   count+=llround(weight);
   if(lam==0)return;
   auto z=eval(lam,f,n);
   sum[0].add(weight*z.box);sum[1].add(weight*z.zero);
   sum[2].add(weight*z.triangle);sum[3].add(weight*z.kick);
   sum[4].add(weight*z.gradient);sum[5].add(weight*z.blur);
  }
 }
 void output(){
  if(D==2)go<2>();
  if(D==3)go<3>();
  if(D==4)go<4>();
  if(D==5)go<5>();
  assert(count==llround(pow(N,D)));
  cout<<D<<" "<<n<<" "<<L<<" "<<N;
  for(auto s:sum)cout<<" "<<s.u/pow(L,D);
  cout<<endl;
 }
};
#ifndef EXTERNAL
int main(int argc,char**argv){
 cout<<setprecision(16);
 if(argc>1){
  for(auto p:vector<array<int,3>>{{3,4,6},{3,16,12},{3,32,16},{4,32,4}})Test(p[0],p[1],p[2]).output();
  return 0;
 }
 for(int D:{2,3,4}){
  int cap=D==2?2560:D==3?1280:320;
  for(int n=2;5*n*4<=cap;n*=2)
   for(int L=4;5*n*L<=cap;L*=2)
    if(L==4||n<=4||D==3)Test(D,n,L).output();
 }
 for(int n:{2,4,8})Test(5,n,2).output();
}

#endif
