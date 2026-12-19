#include <memory>
int main(){
 cout<<setprecision(17);
 for(double gamma:{0.,.032})for(int change:{0,1})for(int f=0;f<25;f++){
  auto graph=make_unique<Graph>(f);
  State t;
  for(int i=0;i<S;i++){
   int x=i/(50*W),z=i%5,w=i/5%W;
   double phase=change*(w==9)*tau/4;
   t.u[i]=.1*cos(tau*(x/50.+z/5.)+phase)+.07*cos(tau*2*z/5.+phase);
   t.p[i]=0;
  }
  for(int n=0;n<16;n++){
   graph->advance(t,n,gamma);
   cout<<gamma<<" "<<change<<" "<<f<<" "<<n+1;
   for(int x=0;x<2;x++){double m=0;for(int i=0;i<5;i++)m+=t.u[x*50*W+i];cout<<" "<<m/5;}
   cout<<endl;
  }
 }
}
