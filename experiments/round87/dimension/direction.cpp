#define MOMENT_RUN
#include "pulse.cpp"
#include <fstream>
Vec H(Vec v){
 Vec y(v.size()-1);
 for(int i=0;i<(int)y.size();i++)y[i]=v[i]-.5*(v[abs(i-1)]+v[i+1]);
 return y;
}
Vec multiply(const Vec &v,const Vec &a,int n){
 Vec y(n);
 for(int i=0;i<n;i++){
  double acc=0;for(int j=0;j<(int)a.size();j++)acc+=a[j]*(v[i+j]+v[abs(i-j)])*.5;
  y[i]=acc;
 }
 return y;
}
int main(){
 cout<<setprecision(17);
 string key;int d,mode;
 double ratio;
 cin>>ratio;
 Vec P(1301);
 for(auto &c:P)cin>>c;
 while(cin>>key>>d>>mode){
  Vec w(d);
  for(auto &wi:w)cin>>wi;
  int required=840+(mode==3?2600:0);
  L=required+2;
  auto ax=axis(false,false),df=axis(true,false);
  auto mu=(mode==2?df:ax);
  if(mode==4)for(int i=0;i<=L;i++)mu[i]=(ratio*ax[i]+df[i])/(1+ratio);
  L=required;
  for(int power=0;power<=2;power++){
   if(power)mu=H(mu);
   Vec y=mu;double total=w[0];
   for(int i=1;i<d;i++){
    y=join(y,ax,total/(total+w[i]));total+=w[i];
   }
   if(mode==3)y=multiply(multiply(y,P,2141),P,841);
   L=840;
   auto r=temporal(y);
   r[0]=y[0];
   L=required;
   cout<<key<<"_"<<power;
   for(auto x:r)cout<<" "<<x;
   cout<<endl;
  }
 }
}
