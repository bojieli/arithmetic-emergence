#include <random>
#include <memory>
int main(){
 cout<<setprecision(17);
 for(int probe:{0,2}){
  auto a=make_unique<Graph>(probe),b=make_unique<Graph>(probe+1);
  long count=0;
  for(int i=0;i<S;i++)for(int h=0;h<6;h++)for(int j=0;j<3;j++)count+=a->to[i][h][j]!=b->to[i][h][j];
  cout<<"edges "<<probe<<" "<<count<<endl;
  static State x,y;
  if(!probe){
   mt19937 rng(139753);for(int i=0;i<S;i++){x.u[i]=.03*(2.*rng()/rng.max()-1);x.p[i]=.02*(2.*rng()/rng.max()-1);}
   y=x;
   for(int n=0;n<60;n++){
    a->advance(x,n,.032);b->advance(y,n,.032);
    if(x.u!=y.u||x.p!=y.p)abort();
   }
   cout<<"matched 60 "<<S<<endl;
  }else{
   for(double amp:{1.,.05})for(double gamma:{0.,.032}){
    x=State{};int i=no(7,8,4,0);x.u[i]=amp;y=x;
    for(int n=0;n<16;n++){
     a->advance(x,n,gamma);b->advance(y,n,gamma);
     cout<<"local "<<amp<<" "<<gamma<<" "<<n+1<<" "<<x.u[i]<<" "<<y.u[i]<<" "<<(y.u[i]-x.u[i])/amp<<endl;
    }
   }
  }
 }
}
