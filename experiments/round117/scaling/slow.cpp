#include <array>
#include <cmath>
#include <iostream>
#include <iomanip>
using namespace std;
using V=array<double,25>;
constexpr double K=.20890894205034952,C=12*(1+K),A=84.79318771573914,B=35.209983648649875;
constexpr double G=3.963345220277856e-05,Z=.9999938205294321,E2=1.0000030897400576,E3=1.0000092692201723,D=.0008594220713669458;
int id(int x,int z){return (x+5)%5*5+(z+5)%5;}
double avg(const V& f,int j){j=j/5*5;return .2*(f[j]+f[j+1]+f[j+2]+f[j+3]+f[j+4]);}
V force(const V& p,double g){
 V m,w,t,h,L,F;
 for(int i=0;i<25;i++){
  m[i]=avg(p,i);w[i]=p[i]-m[i];t[i]=p[i]*p[i];
 }
 for(int i=0;i<25;i++){
  int x=i/5,z=i%5;double a=0,b=0,c=0;
  for(int j:{id(x+1,z),id(x-1,z),id(x,z+x),id(x,z-x)}){
   a+=K*(p[j]-p[i]);b+=.5*K*pow(w[j]-w[i],2);
   c+=K*(m[i]+m[j])*(w[i]-w[j]);
  }
  double q=t[i]-avg(t,i);
  h[i]=E3*b+D*q*q;
  L[i]=E2*a-G*p[i]*t[i]+g*(E3*c+4*D*p[i]*m[i]*q);
 }
 for(int i=0;i<25;i++)F[i]=(L[i]+g*avg(h,i))/Z;
 return F;
}
int main(){
 int kind,N;double g;
 cout<<setprecision(17);
 while(cin>>kind>>g>>N){
  V a,f,b;for(auto& u:f)cin>>u;a=f;
  double h=6.4/N;
  V s=force(a,g);
  for(int i=0;i<25;i++)b[i]=a[i]+.5*h*h*s[i];
  for(int t=1;t<N;t++){
   s=force(b,g);
   for(int i=0;i<25;i++)a[i]=2*b[i]-a[i]+h*h*s[i];
   swap(a,b);
  }
  double m=0,p=0,n=0;
  for(int i=0;i<25;i++){m+=b[i]/25;p+=b[i]*f[i];n+=f[i]*f[i];}
  cout<<kind<<" "<<g<<" "<<N<<" "<<m<<" "<<p/n<<"\n";
 }
}
