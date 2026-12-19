#include <cmath>
#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
using Z=complex<double>;
constexpr double K=.20890894205034952,A=84.79318771573914,C=12*(1+K);
constexpr double pi=3.14159265358979323846264338;
struct Background{double a,b;};
struct Wave{Z f,g;};
struct Launch{double l,q; Z prev;};
inline double F(double u){return u*(-1+.2*log(fabs(u)));}
inline double fp(double u){return -.8+.2*log(fabs(u));}
template<typename T> void wrap(vector<T>&v,int n){
 for(int j=0;j<5;j++){v[j]=v[n+j];v[n+5+j]=v[5+j];}
}
int main(){
 cout<<setprecision(17);
 int n,id;double j;
 while(cin>>id>>n>>j){
  Launch k[4];vector<Wave> z[4],prev[4];
  for(int r=0;r<4;r++){
   double x,y;cin>>k[r].l>>k[r].q>>x>>y;k[r].prev=Z(x,y);
   z[r].resize(n+10);prev[r].resize(n+10);
   for(int i=5;i<n+5;i++){
    z[r][i]={polar(1.,k[r].q*(i-5)),0.};
    prev[r][i]={z[r][i].f*k[r].prev,0.};
   }
  }
  vector<Background> p(n+10,{A,-A}),x=p;
  vector<double> s(n+10),avg(n+10),mix(n+10);
  for(int i=5;i<n+5;i++)s[i]=j*cos(2*pi*(i-5)/n);
  double cycle=0;
  for(int t=-(2*n+n/2);t<n/4+8;t++){
   double level=t<-n/2?.5-.5*cos(pi*(t+2*n+n/2)/(2*n)):1.;
   if(t>=0){
    if(t%8==0){
     cycle=0;
     cout<<id<<" "<<t;
     for(int r=0;r<4;r++){
      Wave &v=z[r][5];cout<<" "<<v.f.real()<<" "<<v.f.imag()<<" "<<v.g.real()<<" "<<v.g.imag();
     }
    }
    cycle+=(x[5].a+x[5].b)/16;
    if(t%8==7)cout<<" "<<cycle<<"\n";
    for(int i=5;i<n+5;i++){
     double a=fp(x[i].a),b=fp(x[i].b);
     avg[i]=(a+b)*.5;mix[i]=(a-b)*.5;
    }
    for(int r=0;r<4;r++){
     auto& u=z[r];auto& v=prev[r];wrap(u,n);
     for(int i=5;i<n+5;i++){
      Z a=u[i].f,b=u[i].g;
      Z la=K*(u[i-1].f+u[i+1].f-2.*a)+(u[i-5].f+u[i+5].f-2.*a);
      Z lb=K*(u[i-1].g+u[i+1].g-2.*b)+(u[i-5].g+u[i+5].g-2.*b);
      v[i]={2.*a-v[i].f+.04*(la+(avg[i]-k[r].l)*a+mix[i]*b),2.*b-v[i].g+.04*(-lb+(avg[i]-C+k[r].l)*b+mix[i]*a)};
     }
     swap(u,v);
    }
   }
   wrap(x,n);
   for(int i=5;i<n+5;i++){
    double a=x[i].a,b=x[i].b;
    double la=4*(1+K)*(b-a)+K*(x[i-1].b+x[i+1].b-2*a)+x[i-5].b+x[i+5].b-2*a;
    double lb=4*(1+K)*(a-b)+K*(x[i-1].a+x[i+1].a-2*b)+x[i-5].a+x[i+5].a-2*b;
    p[i]={2*a-p[i].a+.04*(la+F(a)+level*s[i]),2*b-p[i].b+.04*(lb+F(b)+level*s[i])};
   }
   swap(x,p);
  }
 }
}
