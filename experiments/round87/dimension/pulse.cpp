#include <cmath>
#include <cstdio>
#include <vector>
#include <iostream>
#include <iomanip>
#include <string>
using namespace std;
#if !defined(ACTIVE_RUN) && !defined(MOMENT_RUN)
constexpr int L=4*6*47;
#else
#ifdef MOMENT_RUN
int L;
#else
constexpr int L=4*6*47+4;
#endif
#endif
constexpr double h=.19671567867310397;
constexpr double A=84.7944954564049,B=35.20767855410689;
const double u[4]={A,B,B,A};
#ifdef DD_RUN
using Vec=vector<DD>;
#else
using Vec=vector<double>;
#endif

// T_n(.2 cos k + .8 cos 5k). Save the constant term (and optionally subtract the adjacent term).
Vec axis(bool dipole, bool compact) {
 Vec out(L+1);
 if(compact) {
   for(int i=0;i<10;i++) {
     double x=.2*cos(i*acos(-1.)/5)+.8*(i%2?-1:1),p=1,q=x;
     for(int j=0;j<=L;j++){out[j]=out[j]+p/10.; double z=2*x*q-p; p=q; q=z;}
   }
   return out;
 }
 Vec p(5*L+6),q(p.size());q[0]=1;
 for (int n=0;n<=L;n++) {
   out[n]=q[0]-(dipole?q[1]:0);
   if(n==L)break;
   for(int i=0;i<=5*n+5;i++){
     auto f=.2*(q[abs(i-1)]+q[i+1])+.8*(q[abs(i-5)]+q[i+5]);
     p[i]=(n?f:.5*f)-p[i];
   }
   p.swap(q);
 }
 return out;
}

// T_n(aX + bY) moments against product spectral measure,
// multiplied by T_j(X) T_k(Y). n+j+k <= L throughout.
Vec join(const Vec &x,const Vec &y,double a) {
 const int s=L+1;
 Vec out(s),p(s*s),q(s*s);
 for(int j=0;j<=L;j++)for(int k=0;k+j<=L;k++)q[j*s+k]=x[j]*y[k];
 for(int n=0;n<=L;n++){
   out[n]=q[0];double c=n?a:a*.5,d=n?1.-a:(1.-a)*.5;
   for(int j=0;j<L-n;j++){
    auto t=&p[j*s],v=&q[j*s],up=v+s,lo=(j?v-s:up);
    t[0]=c*(up[0]+lo[0])+d*(v[1]+v[1])-t[0];
    for(int k=1;k<L-n-j;k++)
      t[k]=c*(up[k]+lo[k])+d*(v[k-1]+v[k+1])-t[k];
   }
   p.swap(q);
 }
 return out;
}
Vec temporal(Vec q){
 Vec p=q,out{1};
 for(int n=0;n<L;n++){
   double c=2+h*h*(.2*log(u[n%4])-.8-7.5),d=h*h*7.5*.5;
   for(int j=0;j<L-n;j++)p[j]=c*q[j]+d*(q[abs(j-1)]+q[j+1])-p[j];
   p.swap(q);
   if(n%4==3)out.push_back((q[0]+p[0])*.5);
 }
 return out;
}
#if !defined(ACTIVE_RUN) && !defined(MOMENT_RUN)
int main(){
 cout<<setprecision(17);
 auto base=axis(false,false),diff=axis(true,false),shortaxis=axis(false,true);
 string id; int d,mode;
 while(cin>>id>>d>>mode){
   vector<double> weights(d);
   for(auto &v:weights)cin>>v;
   Vec f=mode==2?diff:base;
   double sum=weights[0];
   for(int i=1;i<d;i++){
     double s=sum+weights[i];
     f=join(f,(i==d-1&&mode==1)?shortaxis:base,sum/s);
     sum=s;
   }
   auto v=temporal(f);
   cout<<id; for(auto y:v)cout<<" "<<y;cout<<endl;
 }
}
#endif
