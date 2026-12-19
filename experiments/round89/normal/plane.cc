#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>
using namespace std;
int main(){
 const double K=.20890894205034952,pi=acos(-1.);
 auto index=[](int s,int x,int d){return 200*s+40*((x+5)%5)+(d+40)%40;};
 int id,top;
 while(cin>>id>>top){
  vector<double> u(400),past(400),next(400),cell(5);
  for(double&x:cell)cin>>x;
  for(double&x:past)cin>>x;
  for(double&x:u)cin>>x;
  for(int t=0;t<=2048;t++){
   if(!(t%8)){
    long double re=0,im=0;
    for(int s=0;s<2;s++)for(int x=0;x<5;x++)for(int d=0;d<40;d++){
      double v=(u[index(s,x,d)]-u[index(s,x,0)])*cell[x]*(s&&top?-1:1);
      re+=v*cos(2*pi*d/40);im-=v*sin(2*pi*d/40);
    }
    cout<<setprecision(17)<<id<<" "<<t<<" "<<double(re)<<" "<<double(im)<<"\n";
   }
   if(t==2048)break;
   for(int s=0;s<2;s++)for(int x=0;x<5;x++)for(int d=0;d<40;d++){
    int i=index(s,x,d);
    double v=u[i],a=v*(-1+.2*log(abs(v)));
    for(int j:{-5,-1,1,5}){
      double b=u[index(1-s,x+j,d)]+u[index(1-s,x,d+(8*x*j)%40)]+u[index(1-s,x,d+j)];
      a+=(abs(j)==1?K:1.)*(b-3*v);
    }
    next[i]=2*v-past[i]+.04*a;
   }
   past.swap(u);u.swap(next);
  }
 }
}
