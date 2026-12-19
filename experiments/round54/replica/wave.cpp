#include <algorithm>
#include <array>
#include <cmath>
#include <cassert>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
constexpr int side=64,stride=8,volume=side*side*side*stride;
int at(int x,int y,int w,int z){return (((x+32)*side+y+32)*side+w+32)*stride+z;}
struct Field{
 vector<double> val;
 vector<int> touched;
 Field():val(volume,0.){}
 void add(int j,double v){
  if(val[j]==0)touched.push_back(j);
  val[j]+=v;
 }
 void clear(){for(int i:touched)val[i]=0;touched.clear();}
 void copy(const Field &x){clear();for(int i:x.touched)add(i,x.val[i]);}
};
using Reading=array<long double,3>;
Reading measure(const Field &u){
 Reading d={};
 for(int i:u.touched){
  int j=i/stride,w=j%64-32,y=j/64%64-32,x=j/4096-32;
  d[0]+=u.val[i];
  if(abs(y)<=2 && abs(w)<=2){
   if(x>=-3 && x<=9)d[1]+=u.val[i];
   if(abs(x)<=2)d[2]+=u.val[i];
  }
 }
 return d;
}
int P,q;
string rule;
void step(const Field &v,const Field &u,Field &out,int t){
 out.clear();
 bool twist=rule!="flat" && !(rule=="early" && t>0) && !(rule=="late" && t==0);
 double h=rule=="original"?.04:rule=="long"?0.:.01;
 double g=rule=="original"?0.:.04;
 double weight=1.96-6*(h+g);
 // First scatter all current contributions, then subtract the old sample.
 // Nonzero early sparse arrivals have positive propagation weights.
 for(int i:u.touched){
  double f=u.val[i];
  if(f==0.)continue;
  int z=i%8,x=i/32768-32;
  out.add(i,(weight+(rule=="linear"?0:.004*log(f*f)))*f);
  for(int n=0;n<2;n++){
   double c=(n?g:h)*f;
   if(c==0)continue;
   int l=n?q:1;
   for(int s:{-l,l}){
    out.add(i+s*32768,c);
    out.add(i+s*8,c);
    int zz=(z+(twist && !(n && rule=="ordinary")?s*x:0)+1000*P)%P;
    out.add(i+s*512+zz-z,c);
   }
  }
 }
 for(int i:v.touched)out.add(i,-v.val[i]);
}
void line(Field &u,int o,int b,int k){
 for(int dx=-P/2;dx<=P/2;dx++)u.add(at(o+dx,b,3-abs(b),k),1.);
}
int main(){
 Field zero,A,R,U,V,T;
 cout<<setprecision(20);
 while(cin>>P>>q>>rule){
  int h=P/2;
  for(int o=0;o<P;o++)for(int b=-h;b<=h;b++){
   vector<Reading> B(P);
   for(int k=0;k<P;k++){
    U.clear();line(U,o,b,k);
    step(zero,U,V,1);
    if(rule=="delay")B[k]=measure(V);
    else{step(U,V,T,2);B[k]=measure(T);}
   }
   for(int s=0;s<P;s++)for(int a=-h;a<=h;a++){
    A.clear();A.add(at(o+a,0,0,s),1);
    step(zero,A,R,0);step(A,R,V,1);step(R,V,T,2);
    auto solo=measure(T);
    cout<<o<<" "<<s<<" "<<a<<" "<<b;
    for(int k=0;k<P;k++){
     U.copy(R);
     if(rule!="delay")line(U,o,b,k);
     step(A,U,V,1);
     if(rule=="delay")line(V,o,b,k);
     step(U,V,T,2);
     auto both=measure(T);
     for(int i=0;i<3;i++)cout<<" "<<both[i]-solo[i]-B[k][i];
     cout<<" "<<both[0]<<" "<<B[k][0];
    }
    cout<<"\n";
   }
  }
 }
}
