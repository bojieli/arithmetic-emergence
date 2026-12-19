#include <array>
#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
using namespace std;
constexpr double dt=.19671567867310397,A=84.7944954564049,B=35.20767855410689;
const double Us[]={A,B,B,A};
using V=vector<double>;
void direct(int d,int N){
 int count=1;
 vector<int> stride;
 for(int j=0;j<d;j++){stride.push_back(count);count*=N;}
 V p(count),q(count);p[0]=q[0]=1;
 cout<<"direct"<<d<<" 1";
 for(int t=0;t<8;t++){
  for(int i=0;i<count;i++){
   double s=0.;
   for(int h:stride){
    int k=i/h%N;
    for(int r:{-5,5,-1,1}){
     int ii=i+h*((k+r+N)%N-k);
     s+=(abs(r)==1?.25:1.)*(q[ii]-q[i]);
    }
   }
   p[i]=2*q[i]-p[i]+dt*dt*(s*3/d+q[i]*(.2*log(Us[t%4])-.8));
  }
  p.swap(q);
  if(t%4==3)cout<<" "<<(p[0]+q[0])*.5;
 }
 cout<<"\n";
}
struct World{
 int d,q,n;
 vector<array<int,16>> adj;
 V p,u;
 vector<int> image;
 World(int d_,int q_,double amp,bool allz,bool copy,bool tangent):d(d_),q(q_),n(d==4?50000:5000),adj(n),p(n),u(n),image(n){
  for(int i=0;i<n;i++){
   int z=i%5,x=i/5%10,y=i/50%10,w=i/500%10,t=i/5000%10;
   image[i]=z+5*x+50*y+500*((w+t)%10);
   bool active=x==0&&y==0&&(allz||!z)&&(copy?(w+t)%10==0:!w&&!t);
   u[i]=p[i]=(tangent?0:((x+y+w+t)%2?-A:A))+(active?amp:0);
   int k=0,stride=5;
   for(int coord:{x,y,w,t}){
    if(k==4*d)break;
    for(int s:{-1,1,-5,5}){
     int next=(coord+s+10)%10, nextz=(z+(stride==50?q*x*s:0)+1000)%5;
     adj[i][k++]=i+(next-coord)*stride+nextz-z;
    }
    stride*=10;
   }
  }
 }
 void step(int t,bool tangent){
  for(int i=0;i<n;i++){
   double a=u[i],f=tangent?a*(.2*log(Us[t%4])-.8):a*(.1*log(max(1.e-100,a*a))-1.);
   for(int j=0;j<d;j++){
    double s=0;
    for(int k=0;k<4;k++)s+=(k<2?.25:1.)*(u[adj[i][4*j+k]]-a);
    f+=s*(d==4&&j>=2?(j==2?.375:.625):1.);
   }
   p[i]=2*a-p[i]+dt*dt*f;
  }
  u.swap(p);
 }
};
int main(){
 cout<<setprecision(17);
 direct(2,50);direct(3,50);direct(4,50);
 for(int q:{0,1,2})for(bool allz:{false,true})for(double amp:{0.,.1,.02}){
  bool lin=amp==0;
  auto s=lin?1.:amp;
  World plus(3,q,s,allz,false,lin),minus(3,q,-s,allz,false,lin);
  cout<<"twist"<<q<<int(allz)<<(lin?"lin":(amp==.1?"large":"small"));
  for(int t=0;t<=12;t++){
   cout<<" "<<(plus.u[0]-minus.u[0])/(2*s);plus.step(t,lin);minus.step(t,lin);
  }
  cout<<"\n";
 }
 World low(3,1,.1,false,false,false),copy(4,1,.1,false,true,false),single(4,1,.1,false,false,false);
 for(int t=0;t<=64;t++){
  double e=0,s=0,b=0;
  for(int i=0;i<copy.n;i++)e=max(e,abs(copy.u[i]-low.u[copy.image[i]]));
  for(int i=0;i<5;i++){s+=(single.u[i]-low.u[i])/5;b+=(copy.u[i]-low.u[i])/5;}
  cout<<"replica"<<t<<" "<<e<<" "<<copy.u[0]-low.u[0]<<" "<<b<<" "<<single.u[0]-low.u[0]<<" "<<s<<"\n";
  low.step(t,false);copy.step(t,false);single.step(t,false);
 }
}
