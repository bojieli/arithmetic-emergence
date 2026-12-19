#include <cmath>
#include <vector>
#include <array>
#include <iostream>
#include <iomanip>
#include <complex>
using namespace std;
constexpr int m=210,N=400*m;
const double tau=2*acos(-1.), K=.20890894205034952;
int key(int y,int s,int x,int d){return 400*((y+m)%m)+s*200+40*((x+5)%5)+(d+80)%40;}
int main(){
 vector<array<int,12>> nb(N);
 for(int i=0;i<N;i++){
  int x=i/40%5,y=i/400,s=i/200%2,d=i%40,j=0;
  for(int a:{1,-1,5,-5}){
   nb[i][j++]=key(y,1-s,x+a,d);
   nb[i][j++]=key(y+a,1-s,x,d+8*a*x%40);
   nb[i][j++]=key(y,1-s,x,d+a);
  }
 }
 double a,b,cell[5];cin>>a>>b;for(auto&v:cell)cin>>v;
 for(double amp:{80.,100.})for(double eps:{.0001,.001,.1,1.}){
  vector<double> u(N),p(N);
  for(int i=0;i<N;i++){
   double sign=i/200%2?-1:1;
   double theta=tau*(i%40)/40;
   double c=cell[i/40%5]*(amp+eps*cos(tau*(i/400)/m));
   u[i]=sign*(84.79318771573914+c*cos(theta));
   p[i]=sign*(84.79318771573914+c*(a*cos(theta)-b*sin(theta)));
  }
  double init=0;
  for(int t=0;t<=4096;t++){
   if(t%2048==0){
    complex<double> z[400]={};
    for(int y=0;y<m;y++){
      auto w=polar(2./m,-tau*y/m);
      for(int i=0;i<400;i++)z[i]+=w*u[400*y+i];
    }
    double total=0;
    for(int j=0;j<10;j++)for(int w=0;w<8;w++){
      complex<double> avg=0;
      for(int k=0;k<5;k++)avg+=z[40*j+w+8*k]/5.;
      for(int k=0;k<5;k++)total+=norm(z[40*j+w+8*k]-avg);
    }
    if(!t)init=total;
    cout<<setprecision(17)<<amp<<" "<<eps<<" "<<t<<" "<<sqrt(total/init)<<endl;
   }
   if(t==4096)break;
   for(int i=0;i<N;i++){
    double x=u[i],s=x*(-1+.2*log(abs(x)));
    const auto&j=nb[i];
    for(int k=0;k<12;k+=3)s+=(k<6?K:1.)*(u[j[k]]+u[j[k+1]]+u[j[k+2]]-3*x);
    p[i]=2*x-p[i]+.04*s;
   }
   p.swap(u);
  }
 }
}
