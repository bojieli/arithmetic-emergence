#include <array>
#include <cmath>
#include <iostream>
#include <iomanip>
using namespace std;
using field=array<double,625>;
double diff(const field& u,int i){
  int x=i/125,y=i/5%25,z=i%5;
  double s=-3*u[i];
  for(int sign:{-1,1}){
   s+=.25*(u[(x+sign+5)%5*125+5*y+z]+u[125*x+(y+sign+25)%25*5+(z+5+sign*x)%5]);
   s+=u[x*125+(y+25+5*sign)%25*5+z];
  }
  return s;
}
int main(){
 double lam;
 cout<<setprecision(16);
 while(cin>>lam){
  field p,q,v,w,r,h;
  p.fill(1);q.fill(1);v.fill(1);w.fill(1);
  double floor_seen=1.;
  for(int t=0;t<=602;t++){
   if(t==0||t==2) for(int i=0;i<625;i++){
       int x=i/125,y=i/5%25,z=i%5;
       q[i]+=.01*cos(2*M_PI*(t==0?z-2*y:x+y*.2)/5);
   }
   if(t==22||t==302||t==602){
      double s=0;
      for(int j=0;j<625;j++)s+=w[j]*w[j]+pow((w[j]-v[j])/.2,2);
      cout<<sqrt(s/625)<<" ";
   }
   for(int i=0;i<625;i++){
      floor_seen=min(floor_seen,abs(q[i]));
      double l=.2*log(abs(q[i]));
      r[i]=2*q[i]-p[i]+.04*(diff(q,i)+(l-1)*q[i]);
      h[i]=2*w[i]-v[i]+.04*(diff(w,i)+(l-.8-lam)*w[i]);
   }
   p=q;q=r;v=w;w=h;
  }
  cout<<floor_seen<<"\n";
 }
}
