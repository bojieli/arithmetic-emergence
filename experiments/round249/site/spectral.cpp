#include <array>
#include <iostream>
#include <vector>
#include <cmath>
#include <cassert>
#include <iomanip>
using namespace std;
constexpr int T=120;
double k=.20890894205034952/64,J=1+.20890894205034952-k;
const double K=.20890894205034952,C=12*(1+K),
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
 void signal(int L,int d,int ch,int W,int wrap,int parity){
  array<long double,T+1> y{};
  for(int i=0;i<=n;i++)if(v[i]!=0){
   double lambda=.5*C*(1-cos(pi*i/n));
   double u=1,p=0;
   y[0]+=v[i];
   for(int j=0;j<T;j++){
    p-=.04*g[j%4]*g[j%4]*lambda*u*(j?1.:.5);
    u+=p/(g[j%4]*g[(j+1)%4]);
    y[j+1]+=v[i]*u;
   }
  }
  assert(fabs(y[0]-1)<1e-10);
  cout<<L<<" "<<d<<" "<<ch<<" "<<W<<" "<<wrap<<" "<<parity;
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
 if(argc>1&&string(argv[1])=="fifth"){k=0;J=1+K;}
 int A,R,W,tw,p,n;
 cout<<setprecision(17);
 while(cin>>A>>R>>W>>tw>>p>>n){
  Vec U(n);
  for(auto& item:U)cin>>item.lam>>item.w;
  if(W!=A){
   Grid grid(2048);
   for(auto& a:U)grid.deposit(a.lam*1.5,a.w);
   grid.signal(A,2,R,W,tw,p);
  }else{
   Vec unit={{0.,1.}},extra=axis(A,0);
   vector<int> widths=A==12?vector<int>{14,16,20,24,28,30}:vector<int>{120};
   for(int width:widths)for(int b=0;b<=(A==12);b++)for(int d:{3,4}){
    if(argc>1&&d!=3)continue;
    Grid grid(2048);
    auto ring=axis(width,b*p);
    const auto& V=d==4?extra:unit;
    for(auto x:U)for(auto y:ring)for(auto z:V)
     grid.deposit((3./d)*(x.lam+y.lam+z.lam),x.w*y.w*z.w);
    grid.signal(A,d,R,width,b,p);
   }
  }
 }
}
