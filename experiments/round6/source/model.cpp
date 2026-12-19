#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
using V=vector<double>;
int main(int argc,char**argv){int mode=atoi(argv[1]); double amp=.75,ms=mode<4?0.:pow(.8/pow(2.,(mode-4)/2),2);
cout<<setprecision(15);
for(int R:{10,20,40,80}){
 int n=64*R,mid=n/2,det=mid+6*R;
 double h=1./R,dt=h/6,C=.35*.35,M=.45*.45;
 V g(n),v(n),N(n,1),alt(n,1),flux(n),extra(n);
 vector<V> q(4,V(n)),p(q);
 vector<V> rec(3);
 for(int i=0;i<n;i++){
 double x=h*(i-mid);
 double center=mode==2?3.:1.5;
 double u=(abs(x)-center)/1.25;
 p[0][i]=(abs(u)<1?pow(1-u*u,5):0.)*((mode==1||(mode>=5&&mode%2))&&x>0?-1:1);
 if(mode==3)p[0][i]=exp(-.5*x*x);
 for(int a=1;a<4;a++)q[a][i]=exp(-.5*pow((x+6)/.65,2));
 }
 auto en=[&](){double e=0;
 for(int i=0;i<n;i++){
 int j=(i+1)%n;
 e+=v[i]*v[i]+M*g[i]*g[i]+C*pow((g[j]-g[i])*R,2)+N[i]*(p[0][i]*p[0][i]+ms*q[0][i]*q[0][i])+.5*(N[i]+N[j])*pow((q[0][j]-q[0][i])*R,2);
 }return e*h/2;};
 double scale=sqrt(.5/en());for(double& a:p[0])a*=scale;
 auto pot=[&](){
 for(int a=0;a<4;a++){
 for(int i=0;i<n;i++){
 int j=(i+1)%n,k=(i+n-1)%n;
 double d=R*(q[a][j]-q[a][i]);
 auto &rate=(a==3?alt:N);flux[i]=.5*(rate[i]+rate[j])*d;
 if(a==2)extra[i]=N[i]*R*(q[a][j]-2*q[a][i]+q[a][k]);
 if(!a)v[i]+=.5*dt*(C*R*R*(g[j]-2*g[i]+g[k])-M*g[i]+.5*ms*N[i]*q[0][i]*q[0][i]+.25*N[i]*(d*d+pow((q[a][i]-q[a][k])*R,2)));
 }
 for(int i=0;i<n;i++){
 int j=(i+1)%n,k=(i+n-1)%n;
 double f=flux[i]-flux[k];
 if(a==2)f-=extra[j]-2*extra[i]+extra[k];
 p[a][i]+=.5*dt*(R*f-(a==0?ms*N[i]*q[0][i]:0.));
 }
 }};
 auto kin=[&](){
 for(int i=0;i<n;i++){
 v[i]+=.25*dt*N[i]*p[0][i]*p[0][i];
 for(int a=0;a<4;a++)q[a][i]+=.5*dt*(a==3?alt[i]:N[i])*p[a][i];
 }};
 auto speed=[&](double x){double f=mid+x*R;int i=f;return N[i]+(f-i)*(N[i+1]-N[i]);};
 double E0=en(),err=0,x=-6,arrival=0,clock=0,curv=0;
 for(int t=0;t<=18*6*R;t++){
 for(int j=0;j<3;j++)rec[j].push_back(q[j+1][det]);
 if(t%12==0&&amp)err=max(err,abs(en()/E0-1));
 if(t==18*6*R)break;
 double s=speed(x);
 pot();kin();
 clock+=.5*dt*N[mid];
 for(int i=0;i<n;i++){g[i]+=dt*v[i];N[i]=exp(-g[i]);alt[i]=sqrt(N[i]);}
 clock+=.5*dt*N[mid];
 curv=max(curv,2*R*R*abs(N[mid+1]+N[mid-1]-2*N[mid])/N[mid]);
 kin();pot();
 double y=x+.5*dt*(s+speed(x+dt*s));
 if(x<6&&y>=6)arrival=dt*(t+(6-x)/(y-x));
 x=y;
 }
 cout<<R<<" "<<mode<<" "<<E0<<" "<<err<<" "<<clock<<" "<<arrival<<" "<<curv;
 for(auto& r:rec){
 int i=max_element(r.begin(),r.end())-r.begin();
 if(i==0||i+1==int(r.size()))return 1;
 double z=.5*(r[i-1]-r[i+1])/(r[i-1]-2*r[i]+r[i+1]);
 cout<<" "<<dt*(i+z);
 }cout<<"\n";
}}
