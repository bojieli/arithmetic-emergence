#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
int main(){
 cout<<setprecision(17);
 for(int p:{5,7,6}){
  int n=p*p*p;
  vector<double> c(p);for(int z=0;z<p;z++) c[z]=cos(2*acos(-1.)*z/p);
  auto id=[p](int x,int y,int z){return ((x+p)%p*p+(y+p)%p)*p+(z+p)%p;};
  vector<int> l(n),r(n),d(n),u(n);
  for(int i=0;i<n;i++){
   int x=i/p/p,y=i/p%p,z=i%p;l[i]=id(x-1,y,z);r[i]=id(x+1,y,z);d[i]=id(x,y-1,z-x);u[i]=id(x,y+1,z+x);
  }
  for(int a=-1;a<p;a++)for(int b=-1;b<p;b++)for(int j=0;j<(a==-1?1:p);j++){
   vector<double> v(n,1),old(n,1);
   if(b>=0)for(int i=0;i<n;i++)v[i]+=.01*c[(i%p-b*(i/p%p)+p*p)%p];
   for(int t=-p/2;t<=600;t++){
    if(t==0&&a>=0)for(int i=0;i<n;i++)v[i]+=.01*c[(a*(i/p/p)+j)%p];
    if(t>0){
     long double val=0;
     for(int x=0;x<p;x++)for(int z=0;z<p;z++)val+=v[id(x,0,z)]*c[z];
     cout<<p<<" "<<a<<" "<<b<<" "<<j<<" "<<t<<" "<<double(val)<<"\n";
    }
    for(int i=0;i<n;i++)old[i]=(1.92+.004*log(max(1e-100,v[i]*v[i])))*v[i]-old[i]+.01*(v[l[i]]+v[r[i]]+v[d[i]]+v[u[i]]);
    old.swap(v);
   }
  }
 }
}
