#include <memory>
int main(){
 cout<<setprecision(17);
 static State refs[5],t;
 for(double gamma:{0.,.032})for(int two:{0,1})for(int f=0;f<25;f++){
  auto graph=make_unique<Graph>(f);
  for(int i=0;i<S;i++){
   int x=i/(50*W),z=i%5;
   t.u[i]=.1*cos(tau*(x/50.+z/5.))+.07*two*cos(tau*2*z/5.);
   t.p[i]=0;
  }
  graph->advance(t,0,gamma);
  int c=(f/5+f%5)%5;
  double worst=0;
  if(f<5)refs[c]=t;
  for(int i=0;i<S;i++)worst=max(worst,max(abs(t.u[i]-refs[c].u[i]),abs(t.p[i]-refs[c].p[i])));
  cout<<W<<" "<<gamma<<" "<<two<<" "<<f<<" "<<worst;
  for(int j=0;j<5;j++)cout<<" "<<t.u[j+5*(W==20?10:0)];
  cout<<endl;
 }
}
