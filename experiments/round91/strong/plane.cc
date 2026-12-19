#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>
using namespace std;
int main(){
 const double K=.20890894205034952,pi=acos(-1.);
 auto index=[](int s,int x,int d){return 200*s+40*((x+5)%5)+(d+40)%40;};
 int id,top;
 while(cin>>id>>top){
  vector<double> u(400),past(400),next(400),cell(5);
  for(double&x:cell)cin>>x;
  for(double&x:past)cin>>x;
  for(double&x:u)cin>>x;
  int invert=-1;
  for(int t=0;t<=2048;t++){
   bool bad=false;
   for(int i=0;i<400;i++){
    if(!isfinite(u[i])||abs(u[i])>1e8)bad=true;
    if(invert<0&&u[i]*(i<200?1:-1)*(t%8<2||t%8>=6?1:-1)<=0)invert=t;
   }
   if(bad){cout<<id<<" "<<t<<" failure\n";break;}
   if(!(t%8)){
    long double re=0,im=0;
    for(int s=0;s<2;s++)for(int x=0;x<5;x++)for(int d=0;d<40;d++){
      double v=(u[index(s,x,d)]-u[index(s,x,0)])*cell[x]*(s&&top?-1:1);
      re+=v*cos(2*pi*d/40);im-=v*sin(2*pi*d/40);
    }
    long double first=0,total=0;
    for(int s=0;s<2;s++)for(int x=0;x<5;x++)for(int w=0;w<8;w++){
     double mean=0,c=0,d=0;
     for(int z=0;z<5;z++)mean+=u[index(s,x,w+8*z)]/5;
     for(int z=0;z<5;z++){
      double a=u[index(s,x,w+8*z)]-mean;
      total+=a*a;c+=a*cos(2*pi*z/5);d+=a*sin(2*pi*z/5);
     }
     first+=.4*(c*c+d*d);
    }
    cout<<setprecision(17)<<id<<" "<<t<<" "<<double(re)<<" "<<double(im)<<" "<<double(first/total)<<" "<<invert<<"\n";
   }
   if(t==2048)break;
   for(int s=0;s<2;s++)for(int x=0;x<5;x++)for(int d=0;d<40;d++){
    int i=index(s,x,d);
    double v=u[i],a=v*(-1+.2*log(max(abs(v),1e-50)));
    for(int j:{-5,-1,1,5}){
      double b=u[index(1-s,x+j,d)]+u[index(1-s,x,d+(8*x*j)%40)]+u[index(1-s,x,d+j)];
      a+=(abs(j)==1?K:1.)*(b-3*v);
    }
    next[i]=2*v-past[i]+.04*a;
   }
   past.swap(u);u.swap(next);
  }
 }
}
