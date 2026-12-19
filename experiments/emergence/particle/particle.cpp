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
 for(double V:{0.,9.})for(int perturb:{0,1}){
   vector<double> u(N),v(N),w(N);
   u[0]=1;if(perturb)u[1]=.1;
   for(int i=0;i<by[perturb+1];i++)v[i]=u[i]-L(u,i,V)/8;
   double initial=0;
   for(int t=1;t<=R-2;t++){
     int hi=by[t+perturb];
     double energy=0,weight=0,core=0,ip=0,peak=0,mobile=0;
     auto mass=[&](int i){return v[i]*v[i]+u[i]*u[i];};
     for(int i=0;i<hi;i++){
        double y=v[i]-u[i];energy+=.5*y*y+.125*L(u,i,V)*v[i];
        double m=mass(i);weight+=m;ip+=m*m;peak=max(peak,m);
        if(i<by[1])core+=m;
        double s=m;for(int j:e[i])s+=mass(j);mobile=max(mobile,s);
     }
     for(int i=hi;i<by[t+perturb+1];i++){
        double s=0;for(int j:e[i])if(j>=0)s+=mass(j);mobile=max(mobile,s);
     }
     if(t==1)initial=energy;
     cout<<"trace "<<V<<" "<<perturb<<" "<<t<<" "<<core/weight<<" "<<mobile/weight<<" "<<peak/weight<<" "<<weight*weight/ip<<" "<<abs(energy/initial-1)<<" "<<v[0]<<" "<<hi<<"\n";
     if(t<R-2){
       for(int i=0;i<by[t+1+perturb];i++)w[i]=2*v[i]-u[i]-.25*L(v,i,V);
       u.swap(v);v.swap(w);
     }
   }
 }
 // Compact trial vector obtained by unshifted power iteration; support radius <=36.
 vector<double> u(N),v(N);u[0]=1;
 for(int r=1;r<=36;r++){
    double norm=0;
    for(int i=0;i<by[r];i++){v[i]=L(u,i,9);norm+=v[i]*v[i];}
    for(int i=0;i<by[r];i++)v[i]/=sqrt(norm);
    u.swap(v);
 }
 double ray=0,res=0;for(int i=0;i<by[36];i++)ray+=u[i]*L(u,i,9);
 for(int i=0;i<by[37];i++){double a=L(u,i,9)-ray*u[i];res+=a*a;}
 cout<<"defect "<<ray<<" "<<sqrt(res)<<" "<<u[0]*u[0]<<" "<<acos(1-ray/8)<<"\n";
}
