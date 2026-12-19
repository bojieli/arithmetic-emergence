#include "modes.hpp"
struct Grid{
 int r,n,kind,len,count=0;
 F phase{},gauge{},gap{},ad{},distance{},dynamic{};
 array<long double,5> sum{};
 double residual=0.;
 Spectrum last,first;
 V rho{};
 Grid(int r,int n,int kind,int len):r(r),n(n),kind(kind),len(len){gap.fill(10.);}
 void step(int t,const Phase&p,const Spectrum&s){
  F theta;
  for(int j=0;j<5;j++){
   Wave w(s.val[j],p.L5,n);
   theta[j]=w.theta;sum[j]+=theta[j];
  }
  residual=max(residual,s.residual);
  for(int j=0;j<5;j++){
   for(int k=0;k<5;k++){
    if(j!=k)gap[j]=min(gap[j],2*abs(sin(.5*(theta[j]-theta[k]))));
    gap[j]=min(gap[j],2*abs(sin(.5*(theta[j]+theta[k]))));
   }
   if(t==0){first=s;rho[j]=1.;}
   else{
    Z q=inner(s.v[j],last.v[j]);
    phase[j]+=arg(q);
    auto rephase=[&](int i){return polar(1.,1.73*sin(3.901*i+1.23*j));};
    gauge[j]+=arg(q*rephase(count-1)*conj(rephase(count)));
    rho[j]*=q/abs(q);
    for(int k=0;k<5;k++)if(j!=k){
     double z=abs(inner(s.v[k],last.v[j]));
     ad[j]=max(ad[j],z/(2*abs(sin(.5*(theta[j]-theta[k])))));
     distance[j]=max(distance[j],z);
    }
   }
  }
  last=s;count++;
 }
 void emit(){
  for(int j=0;j<5;j++){
   Z z=inner(first.v[j],last.v[j]);
   auto rephase=[&](int i){return polar(1.,1.73*sin(3.901*i+1.23*j));};
   gauge[j]+=arg(z*rephase(count-1)*conj(rephase(0)));
   double pred=arg(rho[j]*z);
   double err=abs(remainder(pred-gauge[j],tau));
   assert(err<1e-8);
   cout<<kind<<" "<<r<<" "<<n<<" "<<len<<" "<<j<<" "<<pred<<" "<<err<<" "<<sum[j]/len<<" "<<gap[j]<<" "<<ad[j]<<" "<<residual<<"\n";
  }
 }
};
int main(){
 cout<<setprecision(18);
 for(int kind:{0,1,2})for(int r:{1,2,-1,-2}){
  vector<Grid> grid;
  for(int n:{1,2,4,8})for(int len=128;len<=16384;len*=2)grid.emplace_back(r,n,kind,len);
  for(int i=0;i<16384;i++){
   Phase p(r,tau*i/16384,kind);
   auto s=p.eig();for(auto &g:grid)if(i%(16384/g.len)==0)g.step(i,p,s);
  }
  for(auto &g:grid)g.emit();
 }
}
