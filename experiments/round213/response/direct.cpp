// Include the R207 complete nonlinear dynamics. Starting the counter at 4
// uses the same checker phase, with a full rather than a half initial kick.
#include "r207.hpp"
int main(int argc,char**argv){
 bool half=argc>1;
 cout<<setprecision(17);
 for(int flip:{0,1}){
  auto *G=new Graph(flip);
  for(double amp:{0.,.01,.47})for(int ch:{-1,0,1,2}){
   State s{};Field t;
   for(int z=0;z<5;z++)s.u[z]=(amp?amp:1.)*(ch<0?(z==0):cos(tau*ch*z/5));
   cout<<flip<<" "<<amp<<" "<<ch;
   for(int n=0;n<=896;n++){
    cout<<" "<<s.u[0]/(amp?amp:1.);
    if(n==896)break;
    if(amp)G->advance(s,half?n:n+4,.032);
    else{
     for(int j=0;j<S;j++)s.p[j]-=(n==0&&half?.5:1.)*dt*g[n%4]*g[n%4]/(eps*eps)*G->lap(s.u,j);
     for(int j=0;j<S;j++)s.u[j]+=dt*s.p[j]/(g[n%4]*g[(n+1)%4]);
    }
   }
   cout<<"\n";
  }
  delete G;
 }
}
