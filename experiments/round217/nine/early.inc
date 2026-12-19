#include <memory>
int main(){
 cout<<setprecision(17);
 auto a=make_unique<Graph>(2),b=make_unique<Graph>(3);
 static State x,y;
 for(double amp:{-.5,-.25,.25,.5})for(double gamma:{.016,.064}){
  x.u.fill(0);x.p.fill(0);int i=no(7,8,4,0);x.u[i]=amp;y=x;
  for(int n=0;n<4;n++){
   a->advance(x,n,gamma);b->advance(y,n,gamma);
   auto d=y.u[i]-x.u[i];
   cout<<amp<<" "<<gamma<<" "<<n+1<<" "<<VALUE/(amp*amp*gamma)<<endl;
  }
 }
}
