#define CHECK
#include "sim.cpp"
#include <iostream>
#include <iomanip>
constexpr bool bond=false;
double energy(Model& m,const Field& u,bool sat){
 Field p(u.size()),w(u.size()),b(u.size());
 m.mean(u,p);
 for(int i=0;i<m.V;i++){
   w[i]=u[i]-p[i];
   double z=p[i]-m.lap(p,i)/C;
   b[i]=sat?z/sqrt(1+z*z):z;
 }
 double total=0;
 for(int i=0;i<m.V;i++)for(int d:{0,1,2,6,7,8}){
   int j=m.adj[i][d];double t=w[i]-w[j];
   total+=(d<6?K:1)*t*(bond?.5*(b[i]+b[j])*t:b[i]*w[i]-b[j]*w[j]);
 }
 return -G*total;
}
int main(){
 cout<<setprecision(17);
 Model m(9,12,1);Field u(m.V),v(m.V),a(m.V),b(m.V);
 for(int i=0;i<m.V;i++){
   u[i]=1.2+sin(.61*i)+.7*cos(.499*i);
   v[i]=cos(.299*i)+.5*sin(.61*i);
 }
 for(int sat:{0,1}){
   m.extra(u,sat);
   double slope=0;for(int i=0;i<m.V;i++)slope-=G*m.r[i]*v[i];
   for(double h:{.01,.001,.0001}){
    for(int i=0;i<m.V;i++){a[i]=u[i]+h*v[i];b[i]=u[i]-h*v[i];}
    double observed=(energy(m,a,sat)-energy(m,b,sat))/(2*h);
    cout<<"derivative "<<sat<<" "<<h<<" "<<slope<<" "<<observed<<" "<<abs(observed/slope-1)<<"\n";
   }
 }
 fill(u.begin(),u.end(),20.);
 for(int z=0;z<m.P;z++){
  double c=cos(2*acos(-1.)*z/m.P);
  u[m.idx(0,0,z,0)]=-20+c;
  u[m.idx(0,0,z,5)]=20+10*c;
 }
 double x=6*(1+K)-10,y=600*(1+K)-10;
 double d=pow(1+pow(20-40/C,2),-1.5);
 for(int sat:{0,1}){
  m.extra(u,sat);
  double total=0;for(int i=0;i<m.V;i++)total+=m.r[i];
  cout<<"source "<<sat<<" "<<G*total/m.P<<" "<<G*.5*(x+(sat?d:1)*y)<<"\n";
 }
}
