#include <cmath>
#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
#include <set>
using namespace std;
int main(){
 const double h=.19671567867310397, A=84.7944954564049, pi=acos(-1.);
 for(int m:{8,16,32,64})for(int b:{0,1,2})for(double eps:{1.e-5})
 for(auto dir:vector<array<int,4>>{{1,1,0,0},{5,3,4,0},{3,1,2,2}}){
   int p=dir[0],n=5*m*p;
   map<int,double> conn;
   const double frac[]={293./1245,41./498,1699./2490};
   int count=0;
   for(auto r:vector<array<int,3>>{{3,3,1},{4,1,0},{4,2,1}}){
    set<array<int,3>> orbit;
    sort(r.begin(),r.end());
    do{
     for(int x:{-1,1})for(int y:{-1,1})for(int z:{-1,1})orbit.insert({x*r[0],y*r[1],z*r[2]});
    }while(next_permutation(r.begin(),r.end()));
    for(auto e:orbit)conn[e[0]*dir[1]+e[1]*dir[2]+e[2]*dir[3]]+=7.5*frac[count]/orbit.size();
    count++;
   }
   vector<pair<int,double>> neighbors(conn.begin(),conn.end());
   vector<double> u(2*n),v(2*n),f(n);
   vector<vector<int>> idx(2*n);
   for(int i=0;i<2*n;i++){
    f[i%n]=cos(2*pi*(i%n)/n);
    v[i]=u[i]=eps*f[i%n];
    for(auto e:neighbors)idx[i].push_back((i<n?n:0)+(i+e.first+n)%n);
   }
   double gamma=b*(.04096586345381526-.00329017182911)/(1.01*1.01);
   vector<double> first(2*n),v1(2*n),v2(2*n);
   auto apply=[&](const vector<double>&from,vector<double>&to,double a,double c){
    for(int i=0;i<2*n;i++){
     double s=0;
     for(size_t j=0;j<neighbors.size();j++)s+=neighbors[j].second*(from[i]-from[idx[i][j]]);
     to[i]=a*from[i]+c*s;
    }
   };
   double past=A,carrier=A;
   int stop=4*int(round(m/h));
   for(int t=0;t<=stop;t++){
    if(!(t%4)){
     long double sum=0;
     for(int i=0;i<n;i++)sum+=(u[i]+u[i+n])*f[i];
     printf("%d %d %.8g %d %d %.17g\n",m,b,eps,p,t,(double)(sum/n));
    }
    if(t==stop)break;
    apply(u,first,0.,1.);
    apply(first,v1,0.,1.);
    apply(v1,v2,1.,-1./15);
    apply(v2,v1,1.,-1./15);
    apply(v1,v2,1.,-2./15);
    for(int i=0;i<2*n;i++){
     double s=-first[i]-gamma*v2[i];
     double base=i<n?carrier:-carrier;
     double diff=u[i]*(.2*log(abs(base))-1)+.2*(base+u[i])*log1p(u[i]/base);
     v[i]=2*u[i]-v[i]+h*h*(s+diff);
    }
    double next=2*carrier-past+h*h*(carrier*(.2*log(abs(carrier))-16));
    past=carrier;carrier=next;
    v.swap(u);
   }
 }
}
