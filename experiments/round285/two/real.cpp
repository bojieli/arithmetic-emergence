#include <algorithm>
#include <cmath>
#include <vector>
#include <cstdlib>
#include <iostream>
#include <iomanip>
#include <stdexcept>
using namespace std;
using V=vector<double>;
const double tau=2*acos(-1.),K0=.20890894205034952;
struct Link{int j;double weight;};
void trial(int m,int q,int b,int n,int L,double gamma,int a,int label,double A0,double B0,double phi){
 const int N=m*m*m;
 auto ix=[=](int x,int y,int z){return ((x%m+m)%m*m+(y%m+m)%m)*m+(z%m+m)%m;};
 double k=K0/n/n,J=1+K0-k,C=12*(1+K0);
 V prev(N),u(N),nx(N),mean(N),charged(N),S(N),f(N),df(N),R(N);
 vector<vector<Link>>links(N);
 for(int x=0;x<m;x++)for(int y=0;y<m;y++)for(int z=0;z<m;z++){
  int i=ix(x,y,z);
  u[i]=prev[i]=A0*cos(tau*((z+b*y)%m)/m)+B0*cos(tau*((a*x)%m-label)/m+phi);
  for(int j:{-1,1,-L,L}){
   double w=abs(j)==1?k:J;
   for(int t:{ix(x+j,y,z),ix(x,y+j,z+q*x*j)})if(t!=i)links[i].push_back({t,w});
  }
 }
 auto avg=[&](const V& a,int i){double v=0.;for(int j=i-i%m;j<i-i%m+m;j++)v+=a[j];return v/m;};
 auto T=[&](const V& a,int i){double v=0.;for(auto e:links[i])v+=e.weight*(a[i]-a[e.j]);return a[i]-v/C;};
 double peak=.26;
 for(int tick=0;tick<32;tick++){
  int r=tick%4;
  double A=.2*log(r==0||r==3?84.79318771573914:35.209983648649875)-.8;
  for(int i=0;i<N;i++){mean[i]=avg(u,i);charged[i]=u[i]-mean[i];}
  for(int i=0;i<N;i++){
   double v=S[i]=T(mean,i),t=1/sqrt(1+v*v);
   f[i]=v*t;df[i]=t*t*t;
  }
  for(int i=0;i<N;i++){
   double lin=A*u[i],M=0.,F=0.,B=0.;
   for(auto e:links[i]){
    int j=e.j;
    double ds=S[i]-S[j],dc=charged[i]-charged[j];
    lin-=e.weight*(u[i]-u[j]);
    F+=e.weight*(f[i]+f[j])*dc;
    B+=e.weight*(f[i]+f[j])*ds;
    M+=.5*e.weight*(ds*ds+dc*dc);
   }
   nx[i]=2*u[i]-prev[i]+.04*(lin+gamma*F);
   R[i]=gamma*(B+df[i]*M)-pow(S[i],5)/pow(n,4);
  }
  // The neutral derivative is the counter average of R. The filter commutes with averaging.
  for(int i=0;i<N;i++)mean[i]=avg(R,i);
  for(int i=0;i<N;i++){nx[i]+=.04*T(mean,i);peak=max(peak,abs(nx[i]));}
  if(peak>=1)throw runtime_error("outside unit tube");
  swap(prev,u);swap(nx,u);

  double mean_out=0;
  for(double f:u)mean_out+=f;
  cout<<' '<<mean_out/N;
 }
 cout<<' '<<peak<<'\n';
}
int main(int argc,char**argv){
 cout<<setprecision(17);
 for(int m:{5,7,9,11})for(int q:{1,-1,2,0})for(int n:{1,4})for(int L:{m,3})for(int test=0;test<=4;test++){
  if(m!=5&&(q==0||n!=1||L!=m||test))continue;
  if((test||!q)&&(m!=5||L!=m||n!=1))continue;
  if(test&&q!=1)continue;
  for(int a=0;a<m;a++)for(int j=0;j<2*m;j++){
   int b=j<m?0:j-m,label=j<m?j:0;
   if(a==0&&label)continue;
   cout<<m<<' '<<q<<' '<<n<<' '<<L<<' '<<test<<' '<<a<<' '<<j;
   trial(m,q,b,n,L,test==2?0.:.032,a,label,test==3?0.:.2,test==4?0.:.06,test==1?0.:tau/(4*m));
  }
 }
}
