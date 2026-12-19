#include <cmath>
#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;
int main(){
 const double h=.19671567867310397, A=84.7944954564049, pi=acos(-1.);
 for(int m:{8,16,32,64})for(int b:{0,1,2,4})for(double eps:{1.e-4,1.e-3})
 for(auto dir:vector<array<int,4>>{{1,1,0,0},{5,3,4,0},{3,1,2,2}}){
   int p=dir[0],n=5*m*p;
   double q=1.0004/(12+8./75)*b/2,w=.25+25*q/9,a=1-37*q/9;
   vector<pair<int,double>> neighbors;
   for(int t=1;t<=3;t++)for(int e:{-1,1}){
    neighbors.push_back({e*dir[t],w});neighbors.push_back({5*e*dir[t],a});
   }
   for(int x:{-5,5})for(int y:{-5,5})for(int z:{-5,5})
    neighbors.push_back({x*dir[1]+y*dir[2]+z*dir[3],q});
   vector<double> u(2*n),v(2*n),f(n);
   vector<vector<int>> idx(2*n);
   for(int i=0;i<2*n;i++){
    f[i%n]=cos(2*pi*(i%n)/n);
    v[i]=u[i]=(i<n?A:-A)+eps*f[i%n];
    for(auto e:neighbors)idx[i].push_back((i<n?n:0)+(i+e.first+n)%n);
   }
   int stop=4*int(round(m/h));
   for(int t=0;t<=stop;t++){
    if(!(t%4)){
     long double sum=0;
     for(int i=0;i<n;i++)sum+=(u[i]+u[i+n])*f[i];
     printf("%d %d %.8g %d %d %.17g\n",m,b,eps,p,t,(double)(sum/n));
    }
    if(t==stop)break;
    for(int i=0;i<2*n;i++){
     double s=0;
     for(size_t j=0;j<neighbors.size();j++)s+=neighbors[j].second*(u[idx[i][j]]-u[i]);
     v[i]=2*u[i]-v[i]+h*h*(s+u[i]*(.1*log(max(u[i]*u[i],1.e-100))-1));
    }
    v.swap(u);
   }
 }
}
