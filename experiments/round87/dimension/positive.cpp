// Independent check. Direct product of spatial Fourier nodes weighted by the trace of M(A)^2 M(B)^2.
#include <iostream>
#include <iomanip>
#include <vector>
#include <algorithm>
#include <cmath>
#include <array>
using namespace std;
struct Axis {double l,h,dk,w;};
struct Sum {double acc=0,c=0;
 void add(double x){double y=x-c,t=acc+y;c=(t-acc)-y;acc=t;}
};
struct Study{
 int d,mode,N;
 double ratio;
 vector<double> P;
 vector<Axis> axes[4];
 Sum vals[5];
 long long count=0;
 static constexpr double cutoff=.85;
 void enumerate(int j,double l,double z,double weight){
  if(j==d){
   const double dt=.19671567867310397;
   const double a0=2+dt*dt*(.2*log(84.7944954564049)-.8);
   const double b0=2+dt*dt*(.2*log(35.20767855410689)-.8);
   double a=a0-dt*dt*l,b=b0-dt*dt*l;
   double C=.5*((a*a-1)*(b*b-1)-2*a*b+1);
   double W=weight*pow(.5*(1+C),600);
   if(mode==3){
    double x=1-l/7.5,m=0,n=0;
    for(int i=1300;i>0;i--){double f=2*x*m-n+P[i];n=m;m=f;}
    double v=P[0]+x*m-n;
    W*=v*v;
   }
   vals[0].add(W);vals[1].add(W*z);vals[2].add(W*z*z);vals[3].add(W*(1-C));vals[4].add(W*(1-C)*(1-C));count++;
   return;
  }
  for(auto &f:axes[j]){
   if(l+f.l>cutoff)break;
   enumerate(j+1,l+f.l,j?z:f.h,weight*f.w);
  }
 }
 void run(const vector<double> &w){
  for (int j=0;j<d;j++){
    for(int i=0;i<=N/2;i++){
      double k=2*acos(-1.)*i/N;
      double dk=1.-cos(k),v=.2*dk+.8*(1-cos(5*k));
      double weight=(i==0||i==N/2?1.:2.)/N;
      if(j==0&&mode==2)weight*=dk;
      if(j==0&&mode==4)weight*=(ratio+dk)/(ratio+1);
      axes[j].push_back({2.5*w[j]*v,v,dk,weight});
    }
    sort(axes[j].begin(),axes[j].end(),[](Axis a,Axis b){return a.l<b.l;});
  }
  enumerate(0,0,0,1);
  cout<<N<<" "<<count;
  for(auto &v:vals)cout<<" "<<v.acc;
  cout<<endl;
 }
};
int main(){
 cout<<setprecision(17);double ratio;cin>>ratio;
 vector<double> P(1301);for(auto &v:P)cin>>v;
 int d,mode;string key;
 while(cin>>key>>d>>mode){
  vector<double> w(d);for(auto &v:w)cin>>v;
  for(int N:{1000,1500}){
   if(mode==3&&N==1000)continue;
   Study s;s.d=d;s.mode=mode;s.ratio=ratio;s.N=mode==3?30000:N;s.P=P;
   cout<<key<<" ";s.run(w);
  }
 }
}
