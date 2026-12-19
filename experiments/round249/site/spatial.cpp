// Independent coordinate recurrence with measured impulse and its X translate.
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
 int d,R,W,b,X;
 while(cin>>d>>R>>W>>b>>X){
  int Y=d>=3?12:1,V=d==4?12:1,N=R*24*Y*W*V;
  auto id=[&](int x,int y,int z,int w,int v){
   if(w<0){w+=W;x-=12*b;}if(w>=W){w-=W;x+=12*b;}
   return ((((v+V)%V*W+w)*R+(z%R+R)%R)*Y+(y+Y)%Y)*24+(x+24)%24;
  };
  vector<array<int,16>> adj(N);
  for(int x=0;x<24;x++)for(int y=0;y<Y;y++)for(int z=0;z<R;z++)for(int w=0;w<W;w++)for(int v=0;v<V;v++){
   int t=0;auto &a=adj[id(x,y,z,w,v)];
   for(int j:{1,-1,5,-5}){
    a[t++]=id(x+j,y,z,w,v);
    if(d>=3)a[t++]=id(x,y+j,z+j*x,w,v);
    a[t++]=id(x,y,z+(d==2?j*x:0),w+j,v);
    if(d==4)a[t++]=id(x,y,z,w,v+j);
   }
  }
  vector<double> last(N),u(N),v(N);u[X]=1;last[X]=1;
  cout<<d<<" "<<R<<" "<<W<<" "<<b<<" "<<X;
  for(int n=0;n<120;n++){
   double c=(n?.04:.02)*g[n%4]/g[(n+1)%4]*3/d,f=g[(n+3)%4]/g[(n+1)%4];
   for(int i=0;i<N;i++){
    double a=-2*d*u[i],h=a;
    for(int j=0;j<2*d;j++){a+=u[adj[i][j]];h+=u[adj[i][j+2*d]];}
    v[i]=u[i]+f*(u[i]-last[i])+c*(k*a+J*h);
   }
   cout<<" "<<v[X]<<" "<<v[X+12];last.swap(u);u.swap(v);
  }
  cout<<"\n";
 }
}
