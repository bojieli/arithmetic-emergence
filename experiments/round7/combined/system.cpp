#include <cmath>
#include <vector>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <iomanip>
using namespace std;
using V=vector<double>;
int main(int argc,char**argv){
 const int R=atoi(argv[1]),mid=40*R,n=2*mid,rec=mid+12*R;
 const double amp=atof(argv[2]),eps=atof(argv[3]),ell=.25,om=.8,eta=.6,
 h=1./R,dt=h/5,m2=.45*.45,c2=.35*.35,v=.4,ga=1/sqrt(1-v*v),pi=acos(-1.);
 V I(n),g(n),r(n),a(n),b(n),N(n),x(n),f(n),z(n),sn(n),cs(n),angle(n);
 vector<V> q(3,V(n)),p(q),w(2);
 for(int i=0;i<n;i++){x[i]=h*(i-mid);I[i]=amp/pow(cosh(x[i]/6),2);}
 // fixed point, half periodic ring with even reflection at both ends
 double d=c2*R*R;
 for(int k=0;k<60;k++){
 for(int i=0;i<=mid;i++){
 double D=m2+2*d-(i?d*(i==mid?2:1)*a[i-1]:0.);
 a[i]=d*(i==0?2:1)/D;
 b[i]=(I[i]*exp(-g[i])+(i?d*(i==mid?2:1)*b[i-1]:0.))/D;
 }
 g[mid]=b[mid];for(int i=mid-1;i>=0;i--)g[i]=b[i]+a[i]*g[i+1];
 }
 for(int i=1;i<mid;i++)g[mid+i]=g[mid-i];
 double res=0;
 for(int i=0;i<n;i++){
 N[i]=exp(-g[i]);
 res=max(res,abs(d*(g[(i+1)%n]+g[(i+n-1)%n]-2*g[i])-m2*g[i]+N[i]*I[i]));
 double X=ga*(x[i]+12)/ell,s=eta*X,t=-om*v*X,y=eta/om*sin(t)/cosh(s);
 q[2][i]=4*atan(y);p[2][i]=4*ga*eta/ell*(cos(t)+eta/om*v*sin(t)*tanh(s))/cosh(s)/(1+y*y);
 q[1][i]=q[0][i]=exp(-.5*pow((x[i]+12)/.9,2));
 }
 assert(res<1e-10);
 double E=N[mid-12*R]*ga,T=0,tau=0,L=0;
 for(int i=mid-12*R;i<=rec;i++){
 double wt=h*(i==mid-12*R||i==rec?.5:1),speed=sqrt(1-pow(N[i]/E,2));
 T+=wt/(N[i]*speed);tau+=wt*N[i]/(E*speed);L+=wt/N[i];
 }
 auto energy=[&](){
 double e=0;
 for(int i=0;i<n;i++){
 int j=(i+1)%n,k=(i+n-1)%n;
 e+=N[i]*I[i]+.5*(r[i]*r[i]+m2*g[i]*g[i]+d*pow(g[j]-g[i],2));
 for(int l=0;l<3;l++){
 double B=l==2?ell:1;
 e+=eps*B*(.5*N[i]*p[l][i]*p[l][i]+.25*(N[i]+N[j])*pow((q[l][j]-q[l][i])*R,2));
 if(l==1)e+=.5*eps*N[i]*pow(R*(q[l][j]+q[l][k]-2*q[l][i]),2);
 if(l==2)e+=eps*N[i]*(1-cos(q[l][i]))/ell;
 }
 }return e*h;};
 auto kick=[&](){
 for(int i=0;i<n;i++)r[i]+=.5*dt*(d*(g[(i+1)%n]+g[(i+n-1)%n]-2*g[i])-m2*g[i]+N[i]*I[i]);
 for(int l=0;l<3;l++){
 double B=l==2?ell:1;
 for(int i=0;i<n;i++){
 int j=(i+1)%n,k=(i+n-1)%n;
 double a=R*(q[l][j]-q[l][i]),b=R*(q[l][i]-q[l][k]);
 f[i]=.5*(N[i]+N[j])*a;
 double u=.25*(a*a+b*b);
 if(l==1){z[i]=N[i]*(a-b);u+=.5*(a-b)*(a-b);}
 if(l==2){sn[i]=sin(q[l][i]);cs[i]=cos(q[l][i]);u+=(1-cs[i])/(ell*ell);}
 r[i]+=.5*dt*eps*B*N[i]*u;
 }
 for(int i=0;i<n;i++){
 int j=(i+1)%n,k=(i+n-1)%n;
 double u=R*(f[i]-f[k]);
 if(l==1)u-=R*(z[j]+z[k]-2*z[i]);
 if(l==2)u-=N[i]*sn[i]/(ell*ell);
 p[l][i]+=.5*dt*u;
 }
 }};
 auto kin=[&](){
 for(int l=0;l<3;l++)for(int i=0;i<n;i++){
 double a=.5*dt*N[i]*p[l][i];
 q[l][i]+=a;r[i]+=.5*eps*(l==2?ell:1)*a*p[l][i];
 }};
 double E0=energy(),drift=0,prev=-100,arrival=0,centerTime=0,minN=N[mid],lastN=N[mid],portion=0;
 for(int t=0;t<65*5*R;t++){
 if(t%R==0)drift=max(drift,abs(energy()-E0));
 if(t*dt<36)for(int l=0;l<2;l++)w[l].push_back(q[l][rec]);
 if(!arrival&&(t%4==0||t*dt>T-5)){
 double e=0,xm=0,core=0;
 for(int i=0;i<n;i++){
 int j=(i+1)%n;
 double a=N[i]*(.5*p[2][i]*p[2][i]+(1-cos(q[2][i]))/(ell*ell)),b=.25*(N[i]+N[j])*pow(R*(q[2][j]-q[2][i]),2);
 e+=a+b;xm+=x[i]*a+(x[i]+h/2)*b;
 if(abs(x[i]-12)<4*ell/eta)core+=a+b;
 }
 double X=xm/e;
 if(X>=12){assert(prev>10 && t*dt>T-4);arrival=dt*(t-1+(12-prev)/(X-prev));portion=core/e;}
 prev=X;
 }
 if(arrival&&t*dt>36)break;
 kick();kin();
 for(int i=0;i<n;i++){g[i]+=dt*r[i];N[i]=exp(-g[i]);}
 kin();kick();
 if(t*dt<30)centerTime+=.5*dt*(lastN+N[mid]);
 lastN=N[mid];
 }
 if(!arrival)arrival=-1;
 cout<<setprecision(14)<<R<<" "<<amp<<" "<<eps<<" "<<res<<" "<<minN<<" "<<centerTime<<" "<<L;
 for(auto& s:w){int i=max_element(s.begin(),s.end())-s.begin();assert(i&&i+1<(int)s.size());cout<<" "<<dt*(i+.5*(s[i-1]-s[i+1])/(s[i-1]-2*s[i]+s[i+1]));}
 cout<<" "<<T<<" "<<tau<<" "<<arrival<<" "<<portion<<" "<<prev<<" "<<E0<<" "<<drift<<"\n";
}
