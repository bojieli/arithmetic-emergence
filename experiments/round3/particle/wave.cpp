#include <array>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <algorithm>
#include <vector>
#include <cassert>
using namespace std;
int main(){
 cout<<setprecision(16);
 constexpr double tuned=7.474021898415632;
 for(int n:{11,19,31}){
  int N=n*n*n;
  vector<array<int,4>> g(N);
  auto id=[&](int x,int y,int z){return ((x+n)%n*n+(y+n)%n)*n+(z+n)%n;};
  for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<n;z++)
    g[id(x,y,z)]={id(x+1,y,z),id(x-1,y,z),id(x,y+1,z+x),id(x,y-1,z-x)};
  for(double amp:{.25,.8,.95,1.,1.07,1.14,1.20,1.30})for(double V:{0.,tuned}){
   if(V==0 && amp!=1.14)continue;
   vector<double> u(N),v(N),w(N);
   auto next=[&](const vector<double>& f,int i){
       double a=f[i];auto [x,y,z,d]=g[i];
       double val=a+.25*(f[x]+f[y]+f[z]+f[d]);
       if(abs(a)>.32){
          double s=min(1.,(abs(a)-.32)/.10);
          val-=.25*V*s*s*(3-2*s)*a;
       }
       return val;
   };
   u[0]=amp;
   for(int i=0;i<N;i++)v[i]=.5*next(u,i);
   double core=0,mincenter=amp,maxoutside=0,rms=0;
   int first=1;
   for(int t=1;t<=2048;t++){
     double wt=0;
     for(int i=0;i<N;i++){
       w[i]=next(v,i)-u[i];
       wt+=v[i]*v[i]+u[i]*u[i];
       if(i)maxoutside=max(maxoutside,abs(v[i]));
     }
     double in=v[0]*v[0]+u[0]*u[0];
     for(int j:g[0])in+=v[j]*v[j]+u[j]*u[j];
     assert(isfinite(wt)&&wt>0);
     core+=in/wt;
     mincenter=min(mincenter,abs(v[0]));
     double err=v[0]/amp-.932*(t%3?-.5:1.);
     rms+=err*err;
     if(t==4||t==64||t==512||t==2048){
       cout<<n<<" "<<amp<<" "<<V<<" "<<first<<" "<<t<<" "<<core/(t-first+1)<<" "<<mincenter<<" "<<maxoutside<<" "<<sqrt(rms/(t-first+1))<<" "<<v[0]<<"\n";
       core=rms=maxoutside=0;mincenter=1e300;first=t+1;
     }
     u.swap(v);v.swap(w);
   }
  }
 }
}
