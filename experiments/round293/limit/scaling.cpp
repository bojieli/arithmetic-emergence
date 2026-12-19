#include "equation.hpp"
int main(){
 cout<<setprecision(17);
 for(int n:{1,2,4,8,16,32,64,128,256,512,1024})for(int typ:{0,1,2,3})for(int b:{0,3}){
  double u=typ>=2?1./n:1;
  Rule r(2,b,.032);cout<<n<<' '<<typ<<' '<<b;
  for(int j=0;j<5;j++){
   A x{},v{};
   for(int i=0;i<5;i++){x[i]=.06*u*cos(delta*(2*i-j));x[5+i]=.2*(typ==3?1:u);}
   double h=.2/n;
   for(int i=0;i<(typ==0?32:32*n);i++){
    double t=e[i%4];
    v=add(v,r.force(scale(x,t),1./n/n),t*h);
    x=add(x,v,h/(t*e[(i+1)%4]));
   }
   cout<<' '<<mean(x);
  }
  cout<<'\n';
 }
}
