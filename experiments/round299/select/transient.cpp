#define EXTERNAL
#include "lattice.cpp"
#include <complex>
using Z=complex<double>;
template<int D> struct Window{
 int L,N,maxJ;
 vector<double> axis;
 array<Sum,8> sums{};
 long long count=0;
 Window(int side,int m):L(side),N(side*10),maxJ(m){
  for(int j=0;j<=N/2;j++)
   axis.push_back(12./D*(K*pow(sin(pi*j/N),2)+((1+K)*4-K)*pow(sin(5*pi*j/N),2)));
  assert(L>10*(.8+.4*(2*maxJ-1)));
 }
 void point(double lam,double mult){
  count+=llround(mult);
  if(lam==0){
   double x=0,p=0;
   int a=0;
   for(int t=-2;t<2*maxJ-1;t++){
    for(int n=0;n<4;n++){
     p+=.1*g[n]*g[n]*(t<0);
     x+=.1*p/(g[n]*g[(n+1)%4]);
    }
    int l=t+1;
    if(l>=1){
     if(l>=2*(1<<a))++a;
     sums[a].add(x*x/(1<<a));
    }
   }
   return;
  }
  // Real oscillation Re(C z^l), with z=exp(i phi).
  double x=.01*lam,A=1+b-x,B=1+1/b-x;
  double q=.5*x*(b+1/b-x)*(A*B+A+B);
  double u=1,p=0;
  for(int t=0;t<4;t++){
   p-=x*g[t]*g[t]*u;
   u+=p/(g[t]*g[(t+1)%4]);
  }
  double s=sqrt(q*(2-q)),beta=(u-1+q)/s;
  Z z(1-q,s),C=Z(1,-beta)*(1.-z*z)/lam;
  Z base=z*z,average=1.;
  for(int j=1,a=0;j<=maxJ;j*=2,a++){
   double val=.5*(norm(C)+real(C*C*base*average));
   sums[a].add(mult*val);
   average*=.5*(1.+base);
   base*=base;
  }
 }
 template<int d> void go(int first=0,int repeats=0,double weight=1,double lam=0){
  if constexpr(d>0){
   for(int j=first;j<=N/2;j++){
    int m=j==first?repeats+1:1;
    go<d-1>(j,m,weight*(D-d+1)*(j&&2*j!=N?2:1)/m,lam+axis[j]);
   }
  }else point(lam,weight);
 }
 void output(){
  go<D>();
  assert(count==llround(pow(N,D)));
  for(int j=1,a=0;j<=maxJ;j*=2,a++)cout<<D<<" "<<L<<" "<<j<<" "<<sums[a].u/pow(L,D)<<endl;
 }
};
int main(){
 cout<<setprecision(14);
 Window<2>(1040,128).output();
 Window<3>(144,16).output();
}
