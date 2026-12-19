#include <algorithm>
#include <array>
#define MOMENT_RUN
#include "basis.hpp"
const int T=2800;
int main(){
 L=T;
 cout<<setprecision(17);
 auto one=axis(false,false),dipole=axis(true,false);
 for(int j=0;j<=T;j++)one[j]-=.4*dipole[j];
 auto two=join(one,one,.5),three=join(two,one,2./3.);
 vector<Vec> measure{one,two,three};
 const int stride=T+4,X=5*(T/2)+480;
 Vec old(X*stride),now(X*stride);
 now[0]=h*h;
 int pos[]={85,83,78,205,203,198,325,323,318,445,443,438};
 for(int t=1;t<=T;t++){
  if(t%4==0){
   cout<<t;
   for(auto x:pos)for(auto &mu:measure){
    double sum=0,comp=0;
    auto v=&now[stride*x];
    for(int j=0;j<t;j++){
     double f=v[j]*mu[j]-comp,z=sum+f;comp=(z-sum)-f;sum=z;
    }
    cout<<" "<<sum;
   }
   cout<<'\n';
  }
  if(t==T)break;
  double c=2+h*h*(.2*log(u[t%4])-.8-7.5);
  for(int x=0;x<=min(t*5,(T-t-1)*5+480);x++){
   auto b=&old[stride*x],v=&now[stride*x],xm=&now[stride*abs(x-1)],xp=&now[stride*(x+1)],xl=&now[stride*abs(x-5)],xr=&now[stride*(x+5)];
   int end=t-(x+4)/5;
   for(int j=0;j<=end;j++){
    double a=(xm[j]+xp[j])*.25+xl[j]+xr[j];
    double y=2.5*((j?v[j-1]:0)+v[j+1]+(j==1?v[0]:0));
    b[j]=c*v[j]-b[j]+h*h*(a+y);
   }
  }
  old.swap(now);
 }
}
