#include "tile.inc"
#include <vector>
int main(){
 cout<<setprecision(17);
 for(int W=10;W<=70;W+=2){
  double k=K/64,J=1+K-k;
  int n=2000*W;
  auto idx=[&](int x,int y,int w,int z){return (((x+20)%20*10+(y+10)%10)*2*W+(w+2*W)%(2*W))*5+(z+100)%5;};
  vector<array<int,12>> adj(n);
  for(int x=0;x<20;x++)for(int y=0;y<10;y++)for(int w=0;w<2*W;w++)for(int z=0;z<5;z++){
   auto &a=adj[idx(x,y,w,z)];int t=0;
   for(int l:{1,-1,5,-5}){a[t++]=idx(x+l,y,w,z);a[t++]=idx(x,y+l,w,z+l*x);a[t++]=idx(x,y,w+l,z);}
  }
  int zero=idx(5,5,0,0);
  // Reciprocity of the linear graph polynomial permits reading both image amplitudes from one launch.
  vector<double> u(n),p(n);u[zero]=1;
  for(int t=0;t<=140;t++){
   cout<<u[zero]+u[idx(5,5,W,0)]<<" "<<u[zero]+u[idx(15,5,W,0)]<<" ";
   if(t==140)break;
   double h=.025*64*(t?1:.5)*g[t%4]*g[t%4];
   for(int i=0;i<n;i++){
    double a=0,b=0;
    for(int j=0;j<6;j++){a+=u[adj[i][j]]-u[i];b+=u[adj[i][j+6]]-u[i];}
    p[i]+=h*(a*k+b*J);
   }
   for(int i=0;i<n;i++)u[i]+=.025*p[i]/(g[t%4]*g[(t+1)%4]);
  }
  cout<<endl;
 }
}
