#define MIXED_RUN
#include "active.cpp"
int main(){
 cout<<setprecision(17);
 double ratio;cin>>ratio;
 auto base=axis(false,false),diff=axis(true,false),shortaxis=axis(false,true);
 auto s=diff;
 for(int i=0;i<=L;i++)s[i]=(ratio*base[i]+diff[i])/(1+ratio);
 string label;double a;
 while(cin>>label>>a){
  auto mu=(a<0?join(diff,shortaxis,.5):join(s,base,a));
  auto y=temporal(mu);cout<<label;for(auto z:y)cout<<" "<<z;
  trial(mu,24);trial(mu,48);cout<<"\n";
 }
}
