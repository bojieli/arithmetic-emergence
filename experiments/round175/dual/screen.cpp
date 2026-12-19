#include <cmath>
#include <iostream>
#include <complex>
#include <vector>
#include <iomanip>
#include <algorithm>
using namespace std;
using C=complex<double>;
int main(){
 const int N=4800;const double pi=acos(-1.),del=2*pi/5,dx=.025,eps=.125;
 const double K=.20890894205034952,eta=1+.04*(.2*log(84.79318771573914)-.8),g[]={1,eta,eta,1},H=pow((1+1/eta)/2,2),h=1+K-K*eps*eps;
 const double B=H*(1+eta*eta)/2,c=sqrt(B*(1+K)),lam=2-2*cos(del),m2=B*K*lam;
 double w,R,F,offset;
 cout<<setprecision(15);
 while(cin>>w>>R>>F>>offset){
 const double om=sqrt(m2+c*c*w*w),v=c*c*w/om,chirp=-om*om*om/(F*c*c*m2);
 double x0=offset>90?-v*30/c:offset;
 if(abs(x0)+R+1.2+2.5>=30)continue;
 cout<<w<<" "<<R<<" "<<F<<" "<<x0;
 vector<C>u(N),p(N);
 for(int j=0;j<N;j++){
  double y=(j-N/2)*dx-x0;
  if(abs(y)>=R)continue;
  double f=pow(cos(pi*y/(2*R)),2),df=-pi*sin(pi*y/R)/(2*R);
  C phase=polar(.15,w*y+.5*chirp*y*y);
  u[j]=f*phase;p[j]=phase*C(-v*df,-(om+v*chirp*y)*f)/H;
 }
 for(auto a:{&u,&p})for(int k=0;k<24;k++){
  auto old=*a;
  for(int j=0;j<N;j++){
   C z{};for(int l=-2;l<=2;l++)z+=old[(j+N+l)%N];
   (*a)[j]=z*.2;
  }
 }
 for(int n=0;n<=1544;n++){
  if(n==1176||n==1496||n==1536||n==1540||n==1544){
   double q=0,E=0,q0=0,E0=0;
   for(int j=0;j<N;j++){
    double x=-imag(conj(u[j])*p[j]),y=norm(u[j]);
    q+=x;E+=y;
    if(abs(j-N/2)<=160){q0+=x;E0+=y;}
   }
   cout<<" "<<q0/q<<" "<<E0/E;
  }
  double kick=dx*g[n%4]*g[n%4]*(n?1:.5),drift=dx/(g[n%4]*g[(n+1)%4]);
  for(int j=0;j<N;j++){
   auto d2=[&](int l){return 2.*u[j]-u[(j+l)%N]-u[(j+N-l)%N];};
   p[j]-=kick*(K*(lam*u[j]+d2(1))+h/(eps*eps)*d2(5));
  }
  for(int j=0;j<N;j++)u[j]+=drift*p[j];
 }
 cout<<endl;
 }
}
