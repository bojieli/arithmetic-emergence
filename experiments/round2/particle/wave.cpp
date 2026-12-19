#include <cassert>
#include <vector>
#include <array>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <algorithm>
using namespace std;
// Exact BFS through radius 50, compact indexing per (x,y) using a wide vertical stride.
// x,y remain bounded by R. The z range fits in [-R^2,R^2].
constexpr int R=50,B=2*R+1,H=2*R*R+1;
struct Node{int x,y,z;};
vector<Node> nodes;
vector<array<int,4>> e;
vector<int> by;
int main(){
 cout<<setprecision(16);
 vector<vector<int>> idx(B*B);
 auto get=[&](int x,int y,int z,bool create){
     if(abs(x)>R||abs(y)>R||abs(z)>R*R){assert(!create);return -1;}
     auto &v=idx[(x+R)*B+y+R];if(v.empty()){if(!create)return -1;v.resize(H,-1);}
     int &k=v[z+R*R];if(k==-1&&create){k=nodes.size();nodes.push_back({x,y,z});}
     return k;
 };
 get(0,0,0,true);by.push_back(1);
 for(int t=0;t<=R;t++){
   int stop=nodes.size();for(int i=e.size();i<stop;i++){
      auto [x,y,z]=nodes[i];bool make=t<R;
      e.push_back({get(x+1,y,z,make),get(x-1,y,z,make),get(x,y+1,z+x,make),get(x,y-1,z-x,make)});
   }
   if(t<R)by.push_back(nodes.size());
 }
 idx.clear();nodes.clear();int N=e.size();
 auto L=[&](const vector<double> &u,int i,double V){
   double a=(4+(i==0?V:0))*u[i];for(int j:e[i])if(j>=0)a-=u[j];return a;
 };
 vector<double> a(N),b(N),seed;
 // a = e0 - (8+A_complement)^-1 b_neigh
 a[0]=1;
 double V=8;
 for(int r=1;r<=32;r++){
    b[0]=1;
    for(int i=1;i<by[r];i++){double val=0;for(int j:e[i])val+=a[j];b[i]=-val/8;}
    a.swap(b);
    V=8;for(int j:e[0])V+=a[j];
    if(r==10)seed=a;
    if(r==4||r==8||r==10||r==16||r==24||r==32){
        double err=0,maxout=0;
        for(int i=0;i<by[r+1];i++){
          double d=L(a,i,V)-12*a[i];err+=d*d;
          if(i>0)maxout=max(maxout,abs(a[i]));
        }
        cout<<"mode "<<r<<" "<<V<<" "<<sqrt(err)<<" "<<maxout<<"\n";
    }
 }
 for(double dial: {0.,V,V-.02})for(double noise:{0.,.05}){
   vector<double> u(seed),v(N),w(N);
   u[1]+=noise;
   auto K=[&](const vector<double>& f,int i){
      double s=clamp((abs(f[i])-.32)/.10,0.,1.);
      return L(f,i,0.)+dial*s*s*(3-2*s)*f[i];
   };
   for(int i=0;i<by[11];i++)v[i]=u[i]-K(u,i)/8;
   double norm=0;for(double val:a)norm+=val*val;
   for(int t=1;t<=36;t++){
      int hi=by[10+t];
      double wt=0,core=0,maxout=0,err=0;
      for(int i=0;i<max(hi,by[32]);i++){
         double m=u[i]*u[i]+v[i]*v[i];
         wt+=m;if(i<by[1])core+=m;
         if(i>0)maxout=max(maxout,abs(v[i]));
         double r=v[i]-(t%3==0?1:-.5)*a[i];err+=r*r;
      }
      cout<<"trace "<<dial<<" "<<noise<<" "<<t<<" "<<v[0]<<" "<<maxout<<" "<<core/wt<<" "<<sqrt(err/norm)<<"\n";
      if(t<36){
         for(int i=0;i<by[11+t];i++)w[i]=2*v[i]-u[i]-.25*K(v,i);
         u.swap(v);v.swap(w);
      }
   }
 }
}
