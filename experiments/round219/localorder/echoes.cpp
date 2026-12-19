#include <cmath>
#include <vector>
#include <map>
#include <iostream>
#include <iomanip>
#include <numeric>
#include <cassert>
using namespace std;
const double K=.20890894205034952,k=K/64,J=1+K-k,r=1+.04*(.2*log(84.79318771573914)-.8),g[]={1,r,r,1};
using Trace=vector<long double>;
struct Row{int count;double v;};
int main(){
 map<pair<int,int>,vector<Row>> spectral;
 int weak,n,count;double v;
 while(cin>>weak>>n>>count>>v)spectral[{weak,n}].push_back({count,v});
 cout<<setprecision(17);
 for(int width:{60,40,80})for(int weak:{1,0})for(int half:{0,1}){
  if((!weak&&(width!=60||half))||(width!=60&&half))continue;
  int T=weak&&!half&&width==60?15360:512;
  map<int,Trace> echo;
  for(auto& p:spectral){
   if(p.first.first!=weak)continue;
   int n=p.first.second;
   Trace a(T+1);
   for(auto row:p.second)for(int q=0;q<=width/2;q++){
    double y=2*acos(-1.)*q/width;
    double L=row.v+2*(weak*k*(1-cos(y))+J*(1-cos(5*y)));
    double x=.04*L,weight=row.count*((q&&2*q!=width)?2:1);
    double u=1,m=0;
    a[0]+=weight;
    for(int j=0;j<T;j++){
     m-=x*g[j%4]*g[j%4]*u*(half&&j==0?.5:1.);
     u+=m/(g[j%4]*g[(j+1)%4]);
     a[j+1]+=weight*u;
    }
   }
   echo[n]=std::move(a);
  }
  for(int d=1;d<=60;d++)if(60%d==0){
   Trace v(T+1);
   for(auto& p:echo)if(d%p.first==0)for(int i=0;i<=T;i++)v[i]+=p.second[i];
   assert(v[0]==60*60*width*d);
   cout<<width<<" "<<weak<<" "<<half<<" "<<d;
   for(auto x:v)cout<<" "<<double(x/v[0]);
   cout<<"\n";
  }
 }
}
