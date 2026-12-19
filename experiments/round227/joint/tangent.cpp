#include <iostream>
#include <vector>
#include <array>
#include <cmath>
#include <iomanip>
using namespace std;
int main(){
 cout<<setprecision(17);
 double r=1+.04*(.2*log(84.79318771573914)-.8),g[4]={1,r,r,1};
 double K=.20890894205034952,k=K/64,J=1+K-k;
 int R,W,b;
 while(cin>>R>>W>>b){
  int N=R*24*12*W;
  auto id=[&](int x,int y,int z,int w){
   if(w<0){w+=W;x-=12*b;}if(w>=W){w-=W;x+=12*b;}
   return (((w*R+(z%R+R)%R)*12+(y+12)%12)*24+(x+24)%24);
  };
  vector<array<int,12>> adj(N);
  for(int x=0;x<24;x++)for(int y=0;y<12;y++)for(int z=0;z<R;z++)for(int w=0;w<W;w++){
   int t=0;auto &a=adj[id(x,y,z,w)];
   for(int j:{1,-1,5,-5}){
    a[t++]=id(x+j,y,z,w);a[t++]=id(x,y+j,z+j*x,w);a[t++]=id(x,y,z,w+j);
   }
  }
  vector<double> last(N),u(N),v(N);u[0]=1;last[0]=1;
  for(int n=0;n<120;n++){
   double c=(n?.04:.02)*g[n%4]/g[(n+1)%4],f=g[(n+3)%4]/g[(n+1)%4];
   for(int i=0;i<N;i++){
    double a=-6*u[i],d=a;
    for(int j=0;j<6;j++){a+=u[adj[i][j]];d+=u[adj[i][j+6]];}
    v[i]=u[i]+f*(u[i]-last[i])+c*(k*a+J*d);
   }
   cout<<v[0]<<" ";last.swap(u);u.swap(v);
  }
  cout<<endl;
 }
}
