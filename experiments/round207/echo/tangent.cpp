#include "tile.inc"
#include <vector>
int main(){
 cout<<setprecision(17);
 int W;
 while(cin>>W){
  double k=K/64,J=1+K-k;
  int n=400*W;
  auto id=[&](int x,int y,int w){return ((x+20)%20*10+(y+10)%10)*2*W+(w+2*W)%(2*W);};
  vector<array<int,12>> adj(n);
  for(int x=0;x<20;x++)for(int y=0;y<10;y++)for(int w=0;w<2*W;w++){
   int r=0;auto &a=adj[id(x,y,w)];
   for(int l:{1,-1,5,-5}){a[r++]=id(x+l,y,w);a[r++]=id(x,y+l,w);a[r++]=id(x,y,w+l);}
  }
  // Initial double-cover base, plus the difference propagated separately to avoid losing small returns.
  for(int test:{0,1,2}){
   vector<double> u(n),p(n);
   if(test!=2)u[0]=1.;
   if(test!=1)u[id(0,0,W)]=1.;
   if(test!=0)u[id(10,0,W)]=test==2?-1.:1.;
   for(int t=0;t<=70;t++){
    cout<<u[0]<<" ";if(t==70)break;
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
}
