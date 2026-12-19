#include <cmath>
#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
#include <cassert>
using namespace std;
using V=vector<double>;
using Z=complex<double>;
int main(){
 int n,steps;double k,h,w,ratio;
 cout<<setprecision(16);
 while(cin>>n>>k>>h>>steps>>w>>ratio){
 V b(n),a(n),g(n),v(n),u(n),r(n),f(n),N(n),I(n);
 vector<Z> q(n),p(n),F(n);
 double dt=10./steps;
 for(int i=0;i<n;i++){
 cin>>b[i]>>a[i]>>g[i]>>f[i];
 N[i]=exp(-g[i]);q[i]=ratio*f[i];p[i]=Z(0,w*f[i]/(N[i]*ratio));r[i]=h*(i+.5);
 }
 auto kick=[&](){
 for(int i=0;i<n;i++){
 double s=norm(q[i]),d=1-log(max(1e-290,s));
 F[i]=-N[i]*d*b[i]*q[i];u[i]=.5*k*N[i]*b[i]*s*(d+1);
 }
 for(int i=0;i<n-1;i++){
 Z grad=q[i+1]-q[i]; double col=.25*k*a[i]*norm(grad),fg=a[i]*(g[i+1]-g[i]);
 Z fq=.5*a[i]*(N[i]+N[i+1])*grad;
 F[i]+=fq;F[i+1]-=fq;
 u[i]+=fg+col*N[i];u[i+1]+=-fg+col*N[i+1];
 }
 F[n-1]-=a.back()*N.back()*q.back();
 u[n-1]+=.5*k*a.back()*N.back()*norm(q.back())-r.back()*g.back();
 for(int i=0;i<n;i++){p[i]+=.5*dt/b[i]*F[i];v[i]+=.5*dt/b[i]*u[i];}
 };
 auto drift=[&](){
 for(int i=0;i<n;i++){q[i]+=.5*dt*N[i]*p[i];v[i]+=.25*dt*k*N[i]*norm(p[i]);}
 };
 auto measure=[&](int t){
 double Em=0,Es=0,Q=0,far=0;
 for(int i=0;i<n;i++){
 double s=norm(q[i]);
 double ggrad=i==n-1?r[i]*g[i]*g[i]:a[i]*pow(g[i+1]-g[i],2);
 double scaled=(ggrad+b[i]*v[i]*v[i])/(2*k);
 Es+=scaled;
 if(r[i]>5)far+=scaled;
 Em+=.5*b[i]*N[i]*(norm(p[i])+s*(2-log(max(1e-290,s))));
 Em+=i==n-1?.5*a[i]*N[i]*s:.25*a[i]*(N[i]+N[i+1])*norm(q[i+1]-q[i]);
 Q+=b[i]*imag(conj(q[i])*p[i]);
 }
 double d=4*acos(-1.);
 cout<<t*dt<<" "<<d*Em<<" "<<d*Es<<" "<<d*Q<<" "<<N.front()<<" "<<abs(q.front())/f.front()<<" "<<d*far<<" "<<arg(q.front()*exp(Z(0,-w*t*dt)))<<"\n";
 };
 for(int t=0;t<=steps;t++){
 if(t%(steps/100)==0)measure(t);
 if(t==steps)break;
 kick();drift();
 for(int i=0;i<n;i++){g[i]+=dt*v[i];N[i]=exp(-g[i]);}
 drift();kick();
 }
 }}
