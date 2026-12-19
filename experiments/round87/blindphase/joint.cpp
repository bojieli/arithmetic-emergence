// One frame in each call. No access to experiment metadata.
#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <iostream>
#include <vector>
using namespace std;
using A=array<double,9>;
using C=complex<double>;
double dot(const A& a,const A& b){double x=0;for(int i=0;i<9;i++)x+=a[i]*b[i];return x;}
struct Fit{
 A basis[4];
 double k;
 Fit(double k):k(k){
  for(int j=0;j<9;j++){
   double x=(j-4)*8*k;
   basis[0][j]=cos(x);basis[1][j]=-sin(x);
   basis[2][j]=cos(2*x);basis[3][j]=-sin(2*x);
  }
 }
 double solve(const A& v,C& a,C& b)const{
  double c[4];
  for(int i=0;i<2;i++){
   auto &x=basis[i],&y=basis[i+2];
   double xx=dot(x,x),xy=dot(x,y),yy=dot(y,y);
   double det=xx*yy-xy*xy;
   double vx=dot(v,x),vy=dot(v,y);
   c[i]=(vx*yy-vy*xy)/det;
   c[i+2]=(vy*xx-vx*xy)/det;
  }
  a={c[0],c[1]};b={c[2],c[3]};
  A rem=v;for(int d=0;d<4;d++)for(int i=0;i<9;i++)rem[i]-=basis[d][i]*c[d];
  return dot(rem,rem);
 }
};
int main(){
 constexpr int n=121;
 vector<Fit> grid;
 double step=log(.03/.002)/(n-1);
 for(int i=0;i<n;i++)grid.emplace_back(.002*exp(i*step));
 array<double,n> pooled{};
 double raw[129];
 while(cin.read((char*)raw,sizeof(raw))){
  if(all_of(raw,raw+129,[](double z){return !z;})){pooled.fill(0.);continue;}
  int end=129;
  for(int j=0;j<8;j++){
   end-=8;
   for(int i=0;i<end;i++){double s=0;for(int d=0;d<9;d++)s+=raw[i+d];raw[i]=s/9;}
  }
  A v;for(int i=0;i<9;i++)v[i]=raw[8*i];
  C a,b;array<double,n> rss;
  for(int i=0;i<n;i++)rss[i]=grid[i].solve(v,a,b);
  for(int i=0;i<n;i++)pooled[i]+=rss[i];
  for(int repeat=0;repeat<=1;repeat++){
  if(repeat)rss=pooled;
  int l=min_element(rss.begin(),rss.end())-rss.begin();
  double off=0;
  if(l>0&&l<n-1){
   double den=rss[l-1]+rss[l+1]-2*rss[l];
   if(den>0)off=.5*(rss[l-1]-rss[l+1])/den;
  }
  double k=grid[l].k*exp(step*off);
  double loss=Fit(k).solve(v,a,b);
  double rem=sqrt(loss/max(1e-100,dot(v,v)));
  double phi=arg(-a*a*conj(b));
  double vals[5]={k,abs(a),abs(b),phi,rem};
  cout.write((char*)vals,sizeof(vals));
  }
 }
}

