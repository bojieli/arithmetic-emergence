#include <iostream>
#include <deque>
#include <vector>
#include <cmath>
#include <algorithm>
#include <iomanip>
#include <cassert>
using namespace std;
struct Edge {int v; long double w;};
int main(){
 int n,m;cin>>n>>m;vector<vector<Edge>> adj(n);
 for(int i=0;i<m;i++){int a,b;long double w;cin>>a>>b>>w;adj[a].push_back({b,w});}
 vector<long double>D(n);vector<int>from(n,-1),in(n,1);
 vector<long double>weight(n);
 deque<int>q;
 for(int i=0;i<n;i++)q.push_back(i);
 long long k=0;
 cout<<setprecision(20);
 while(!q.empty()){
  int a=q.front();q.pop_front();in[a]=0;
  for(auto [v,w]:adj[a]){
   if(D[v]>D[a]+w+1e-11L){
    D[v]=D[a]+w;from[v]=a;weight[v]=w;
    if(!in[v]){in[v]=1;q.push_back(v);}
   }
  }
  if(++k%n==0){
   vector<int>tag(n,-1);
   for(int i=0;i<n;i++){
    int v=i;
    while(v>=0 && tag[v]==-1){tag[v]=i;v=from[v];}
    if(v>=0 && tag[v]==i){
     int u=v;long double z=0;
     do{z+=weight[u];u=from[u];}while(u!=v);
     if(z < -1e-9L){
      cout<<"cycle "<<z<<"\n";
      do{cout<<from[u]<<" "<<u<<" "<<weight[u]<<"\n";u=from[u];}while(u!=v);
      return 0;
     }
    }
   }
  }
  assert(k<400000000);
 }
 cout<<"table "<<k<<"\n";
 for(auto v:D)cout<<v<<"\n";
}
