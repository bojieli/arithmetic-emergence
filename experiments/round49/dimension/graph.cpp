#include <algorithm>
#include <array>
#include <iostream>
#include <random>
#include <vector>
#include <cassert>
using namespace std;
struct Study{
  int n,L;
  mt19937 rng;
  vector<array<int,4>> adj;
  Study(int side,int seed,int init):n(side*side),L(side),rng(seed),adj(n){
    vector<int> perm(n);
    for(int i=0;i<n;i++)perm[i]=i;
    if(init==2){
      bool success=false;
      do{
        shuffle(perm.begin(),perm.end(),rng);success=true;
        for(int i=0;i<n;i++)if(backbone(perm[i],perm[(i+1)%n]))success=false;
      }while(!success);
    }
    for(int i=0;i<n;i++){
      adj[i][0]=(i+n-1)%n;adj[i][1]=(i+1)%n;
      int a=perm[i],b=perm[(i+(init==0?2:init==1?L:1))%n];
      adj[a][2]=b;adj[b][3]=a;
    }
  }
  bool backbone(int x,int y){return abs(x-y)==1||abs(x-y)==n-1;}
  bool edge(int x,int y){
    auto &a=adj[x];return a[0]==y||a[1]==y||a[2]==y||a[3]==y;
  }
  int motifs(int x,int y,bool square){
    int c=0;
    if(!square){for(int i:adj[x])if(i>=0)c+=edge(y,i);}
    else for(int i:adj[x])if(i>=0&&i!=y)for(int j:adj[y])if(j>=0&&j!=x&&i!=j)c+=edge(i,j);
    return c;
  }
  int audit(bool square){
    int s=0;
    for(int i=0;i<n;i++){
      for(int j:adj[i])assert(j!=i&&edge(j,i));
      assert(adj[adj[i][2]][3]==i&&!backbone(i,adj[i][2])&&adj[i][3]!=adj[i][2]);
      for(int j:adj[i])if(j>i)s+=motifs(i,j,square);
    }
    assert(s%(3+square)==0);
    return s/(3+square);
  }
  void drop(int i,int j){adj[i][2]=adj[j][3]=-1;}
  void add(int i,int j){adj[i][2]=j;adj[j][3]=i;}
  void stats(int seed){
    mt19937 sampler(seed+6447);
    vector<int> dist(n),queue(n),shell(33);
    for(int t=0;t<12;t++){
      fill(dist.begin(),dist.end(),-1);
      int o=sampler()%n;
      queue[0]=o;dist[o]=0;shell[0]++;
      int count=1;
      for(int i=0;i<count;i++){
        int x=queue[i],r=dist[x]+1;if(r>32)break;
        for(int y:adj[x])if(dist[y]<0){
          dist[y]=r;queue[count++]=y;shell[r]++;
        }
      }
    }
    for(int x:shell)cout<<x<<" ";
  }
  void run(int seed,int init,int rule){
    bool square=rule==1;
    int before=audit(square),value=before,accepted=0,flat=0,valid=0;
    cout<<n<<" "<<seed<<" "<<init<<" "<<rule<<" ";
    stats(seed);
    for(int j=0;j<30*n;j++){
      int a=rng()%n,b=adj[a][2],c;
      if(rng()&1){
        int u=adj[a][rng()%4];
        c=adj[adj[u][rng()%4]][3];
      }else c=rng()%n;
      int d=adj[c][2];
      if(a==c||a==d||b==c||edge(a,d)||edge(c,b))continue;
      valid++;
      int delta=-motifs(a,b,square);drop(a,b);
      delta-=motifs(c,d,square);drop(c,d);
      add(a,d);delta+=motifs(a,d,square);
      add(c,b);delta+=motifs(c,b,square);
      if(delta>0||(rule==2&&delta==0)){
        value+=delta;accepted++;flat+=delta==0;
      }else{drop(a,d);drop(c,b);add(a,b);add(c,d);}
    }
    assert(value==audit(square));
    cout<<before<<" "<<value<<" "<<valid<<" "<<accepted<<" "<<flat<<" ";
    stats(seed);cout<<"\n";
  }
};
int main(){
    for(int side:{64,128})for(int a=0;a<(side==64?3:6);a++)
    for(int init=0;init<3;init++)for(int rule=0;rule<3;rule++){
        int seed=(side==64?301:5101)+a;
        Study(side,seed,init).run(seed,init,rule);
    }
}
