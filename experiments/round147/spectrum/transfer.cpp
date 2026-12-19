#include <cmath>
#include <iostream>
#include <complex>
#include <vector>
#include <iomanip>
using namespace std;
using C=complex<double>;
int main(){
 const int N=4800;const double pi=acos(-1.),del=2*pi/5,dx=.025,eps=.125,w=.10,R=19.5;
 const double K=.20890894205034952,eta=1+.04*(.2*log(84.79318771573914)-.8),g[]={1,eta,eta,1},H=pow((1+1/eta)/2,2),h=1+K-K*eps*eps;
 const double B=H*(1+eta*eta)/2,c=sqrt(B*(1+K)),lam=2-2*cos(del),m2=B*K*lam,om=sqrt(m2+c*c*w*w),v=c*c*w/om,chirp=-om*om*om/(30*c*m2);
 vector<C> u(N),p(N);
 for(int j=0;j<N;j++){
  double y=(j-N/2)*dx+v*30/c;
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
 vector<vector<double>> kernels;
 vector<double> W(1,1);
 for(int pass=1;pass<=20;pass++){
  vector<double> t(W.size()+4);
  for(int j=0;j<(int)W.size();j++)for(int l=0;l<5;l++)t[j+l]+=.2*W[j];
  W=t;if(pass>=16&&pass%2==0)kernels.push_back(t);
 }
 const double a=(sqrt(5.)-1)/4;
 double z[3]={1,1,1},mom[3]={};
 cout<<setprecision(17);
 for(int n=0;n<=1600;n++){
  if(n%4==0){
   int loc;cin>>loc;loc+=N/2;
   for(int r=0;r<3;r++)for(int k=0;k<2;k++){
    double A=8e-11/sqrt((1+4*a*a)/10);
    for(const auto &t:kernels){
     double den=0;C V{};
     for(int l=0;l<(int)t.size();l++){
      int j=loc+l-int(t.size()/2);double angle=del*((j+N/2)%5);
      double M=norm(u[j]+A*z[r]*polar(1.,r*angle+k*pi/3))*t[l];
      den+=M;V+=M*polar(1.,-angle);
     }
     cout<<abs(V)/den<<" ";
    }
   }
   cout<<"\n";
  }
  double kick=dx*g[n%4]*g[n%4]*(n?1:.5),drift=dx/(g[n%4]*g[(n+1)%4]);
  for(int r=0;r<3;r++){mom[r]-=kick*K*(lam+2-2*cos(r*del))*z[r];z[r]+=drift*mom[r];}
  for(int j=0;j<N;j++){
   auto d2=[&](int l){return 2.*u[j]-u[(j+l)%N]-u[(j+N-l)%N];};
   p[j]-=kick*(K*(lam*u[j]+d2(1))+h/(eps*eps)*d2(5));
  }
  for(int j=0;j<N;j++)u[j]+=drift*p[j];
 }
}
