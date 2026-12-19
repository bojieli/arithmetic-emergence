#include <iostream>
#include <vector>
#include <cmath>
#include <cassert>
#include <map>
#include <array>
#include <iomanip>
using namespace std;
constexpr int T=896;
const double K=.20890894205034952,k=K/64,J=1+K-k,C=12*(1+K),
 r=1+.04*(.2*log(84.79318771573914)-.8),g[]={1,r,r,1},pi=acos(-1.);
struct Band{double lam,w;};
using Vec=vector<Band>;
struct Grid{
 const int n;
 vector<double> v;
 explicit Grid(int n):n(n),v(n+1){}
 void deposit(double lambda,double w){
  double z=acos(min(1.,max(-1.,1-2*lambda/C)))*(n/pi);
  int j=floor(z),p=j-7;
  double x=z-p;
  // Lagrange interpolation at nodes p,...,p+15, reflected at both ends.
  static const auto b=[](){
   array<double,16> a{};
   for(int l=0;l<16;l++){
    double f=1;
    for(int h=0;h<16;h++)if(l!=h)f*=l-h;
    a[l]=1/f;
   }
   return a;
  }();
  double left[16],u=1;
  for(int l=0;l<16;l++){left[l]=u;u*=x-l;}
  for(int l=15;l>=0;l--){
   int i=abs(p+l);if(i>n)i=2*n-i;
   v[i]+=w*left[l]*b[l];w*=x-l;
  }
 }
 void signal(int L,int d,int wrap,int ch){
  array<long double,T+1> y{};
  for(int i=0;i<=n;i++)if(v[i]!=0){
   double lambda=.5*C*(1-cos(pi*i/n));
   double u=1,p=0;
   y[0]+=v[i];
   for(int j=0;j<T;j++){
    p-=.04*g[j%4]*g[j%4]*lambda*u;
    u+=p/(g[j%4]*g[(j+1)%4]);
    y[j+1]+=v[i]*u;
   }
  }
  assert(fabs(y[0]-1)<1e-10);
  cout<<L<<" "<<d<<" "<<wrap<<" "<<ch;
  for(auto a:y)cout<<" "<<double(a);
  cout<<"\n";
 }
};
Vec axis(int L,int half) {
 Vec v;
 for(int j=0;j<=L/2-half;j++){
  double x=pi*(j+.5*half)/L;
  v.push_back({4*(k*pow(sin(x),2)+J*pow(sin(5*x),2)),(!half&&(j==0||j==L/2)?1.:2.)/L});
 }
 return v;
}
int main(int argc,char**argv){
 int n=atoi(argv[1]);cout<<setprecision(17);
 map<pair<int,int>,array<Vec,2>> table;
 int L,c,p;double lam,w;
 while(cin>>L>>c>>p>>lam>>w)table[{L,c}][p].push_back({lam,w});
 for(auto& z:table) {
  int L=z.first.first,ch=z.first.second;
  Vec unit={{0,1}},line=axis(L,0),twisted=axis(L,1);
  for(int d:{2,3,4})for(int wrap=0;wrap<=(d>2);wrap++){
   if(d!=3&&L>80)continue;
   if(argc>2&&L>20&&!(d==3&&L==320))continue;
   Grid grid(n);
   for(int parity:{0,1}){
    const auto& W=d>2?(parity&&wrap?twisted:line):unit;
    const auto& V=d==4?line:unit;
    for(auto x:z.second[parity])for(auto y:W)for(auto a:V)
      grid.deposit(3./d*(x.lam+y.lam+a.lam),x.w*y.w*a.w);
   }
   grid.signal(L,d,wrap,ch);
  }
 }
}
