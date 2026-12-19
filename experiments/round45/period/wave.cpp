#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <algorithm>
#include <numeric>
using namespace std;
constexpr double tau=6.2831853071795864769;
int main(){
 cout<<setprecision(16);
 int p,r,c,rate,steps;double amp;
 while(cin>>p>>r>>c>>rate>>steps>>amp){
  const int R=12,B=R+steps+3,N=2*B+1,L=N*N*p;
  const double dt=1./rate;
  vector<double> u(L),v(L),C(p),S(p);
  for(int z=0;z<p;z++){
    double th=tau*(double(((r*z)%p+p)%p)/p);
    C[z]=cos(th);S[z]=sin(th);
  }
  for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++)for(int z=0;z<p;z++){
      int i=((x+B)*N+B+y)*p+z;
      double A=exp(-.06*(x*x+y*y));
      auto init=[&](double t){
        double ang=1.3*t-.55*x;
        return A*(cos(1.1*t)+amp*(C[z]*cos(ang)-S[z]*sin(ang)));
      };
      u[i]=init(0);v[i]=init(-dt);
  }
  for(int j=0;j<=steps;j++){
   int f=R+j+1;
   double EX=0,EY=0,ET=0,MC=0,MT=0,other=0,E=0,line=0,linem=0;
   bool measure=(j%rate)==0;
   for(int x=-f;x<=f;x++){
    int shift=((c*x)%p+p)%p;
    for(int y=-f;y<=f;y++){
     int base=((x+B)*N+B+y)*p;
     double a=0,b=0,h=0,k=0,g=0,G=0,raw=0;
     for(int z=0;z<p;z++){
      int i=base+z,yp=base+p+z+shift-(z+shift>=p?p:0),ym=base-p+z-shift+(z-shift<0?p:0);
      double t=u[i],t2=t*t;
      double acc=(u[i+N*p]+u[i-N*p]+u[yp]+u[ym])-5*t;
      if(t)acc+=.1*t*log(max(1.e-100,t2));
      double next=2*t-v[i]+dt*dt*acc;
      if(measure){
       double d=(next-v[i])/(2*dt);
       a+=C[z]*t;b+=S[z]*t;h+=C[z]*d;k+=S[z]*d;g+=t;G+=d;raw+=t2+d*d;
       E+=(d*d-t*acc+.1*t2)/p;
      }
      v[i]=next;
     }
     if(measure){
       double et=2*(a*a+b*b+h*h+k*k)/(p*p),mc=(g*g+G*G)/(p*p);
       EX+=x*et;EY+=y*et;ET+=et;MC+=mc;other+=raw/p-mc-et;
       if(x==0&&y==0){line=2*a/p;linem=g/p;}
     }
    }
   }
   if(measure)cout<<j*dt<<" "<<(ET>1.e-20?EX/ET:0)<<" "<<(ET>1.e-20?EY/ET:0)<<" "<<ET<<" "<<MC<<" "<<other<<" "<<E<<" "<<line<<" "<<linem<<"\n";
   u.swap(v);
  }
 }
}
