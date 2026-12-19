// Full real five-counter check without temporal demodulation shortcuts.
#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <array>
#include <complex>
#include <cassert>
using namespace std;
using Z=complex<double>;using V=vector<double>;
const double tau=2*acos(-1.),K0=.20890894205034952,C=12*(1+K0);
int mod(int a,int n){return (a%n+n)%n;}
double osc(int t){return (t+4)%4==0||(t+4)%4==3?1.:1+.04*(.2*log(84.79318771573914)-.8);}
int main(){
 int d,L,M,steps,space;double k,g,amp,s,mu,alpha,c2,linear,nom,drift,origin;
 cin>>d>>L>>M>>k>>g>>steps>>space>>amp>>s>>mu>>alpha>>c2>>linear>>nom>>drift>>origin;
 int m=5*d*L,VOL=m*m*m,N=5*VOL;assert(m<=100);
 double e=1./d,h=.2*e,K=K0*e*e,H=1+K0-K,chi=(sqrt(5.)-1)/4;
 vector<Z>X(m),W(m);
 for(int i=0;i<m;i++){
    double ax=0,aw=0;
    for(int r=-M;r<=M;r++){
      double p=tau*r/L,x=exp(-.25*pow(p/s,2)),z=exp(-.25*pow((p-k)/s,2));
      double ph=30*hypot(mu,sqrt(c2)*p)+p*i*h;
      X[i]+=polar(x,ph);W[i]+=polar(z,ph+p*linear);ax+=x;aw+=z;
    }
    X[i]/=ax;W[i]*=amp/aw;
 }
 auto id=[&](int x,int y,int w,int z){
    return (((mod(w,m)*m+mod(y,m))*m+mod(x,m))*5+mod(z,5));
 };
 vector<array<int,18>> edges(N);
 V u(N),p(N),U(N),S(N),b(N),v(N),J(N),M0(N),R(N),PJ(N),force(N);
 for(int w=0;w<m;w++)for(int y=0;y<m;y++)for(int x=0;x<m;x++)for(int z=0;z<5;z++){
    int i=id(x,y,w,z),r=0;
    Z init=X[x]*X[y]*W[w]*(y%5?chi:1.)*polar(1.,2*tau*mod(z-x*y,5)/5);
    u[i]=init.real();p[i]=real(init*Z(1,h*alpha));
    for(int j:{1,-1,4,-4,5,-5}){
      edges[i][r++]=id(x+j,y,w,z);edges[i][r++]=id(x,y+j,w,z+j*x);edges[i][r++]=id(x,y,w+j,z);
    }
 }
 auto Lap=[&](V &a,int i){
   double z=0.;for(int j=0;j<6;j++)z+=K*(a[i]-a[edges[i][j]])+H*(a[i]-a[edges[i][j+12]]);
   return z;
 };
 auto avg=[&](const V&x,V&y){
   for(int i=0;i<N;i+=5){
     double z=0;for(int j=0;j<5;j++)z+=x[i+j]*.2;
     for(int j=0;j<5;j++)y[i+j]=z;
   }
 };
 for(int i=0;i<N;i++)p[i]-=.02*Lap(u,i);
 cout<<setprecision(17);
 for(int t=0;t<=steps;t++){
   avg(u,U);
   for(int i=0;i<N;i++){
     S[i]=U[i]-Lap(U,i)/C;b[i]=S[i]/hypot(1.,S[i]);v[i]=u[i]-U[i]+S[i];
   }
   for(int i=0;i<N;i++){
     double m=0,j=0;
     for(int r=0;r<12;r++){
       int l=edges[i][r];double wt=K*(r<6?.8:.2),dw=v[i]-v[l];
       m+=.5*wt*dw*dw;j+=wt*(b[i]+b[l])*dw;
     }
     J[i]=j;M0[i]=g*(j+m/pow(1+S[i]*S[i],1.5))-pow(e,4)*pow(S[i],5);
   }
   avg(M0,R);avg(J,PJ);
   for(int i=0;i<N;i++)force[i]=-Lap(u,i)+g*(J[i]-PJ[i])+R[i]-Lap(R,i)/C;
   if(t%space==0){
     double I=0,Q=0,P=0,D=0,U2=0,insideI=0,insideQ=0;
     Z center{},phase[5];for(int z=0;z<5;z++)phase[z]=polar(.4,-2*tau*z/5);
     for(int i=0;i<N;i+=5){
       Z a{},p0{};
       for(int z=0;z<5;z++){
          a+=phase[z]*(u[i+z]/osc(t));
          p0+=phase[z]*((osc(t-1)*u[i+z]-osc(t)*p[i+z])/h+.5*h/(e*e)*osc(t)*force[i+z]);
       }
       int j=i/5,x=j%m,y=(j/m)%m,w=j/(m*m),dx=min(x,m-x),dy=min(y,m-y),dw=min(w,m-w);
       double q=-imag(conj(a)*p0);
       I+=norm(a);Q+=q;P+=norm(p0);D+=U[i];U2+=U[i]*U[i];
       if(dx*dx+dy*dy+dw*dw<=400*d*d){insideI+=norm(a);insideQ+=q;}
       if(dx<=2&&dy<=2&&w==0)center+=a*polar(y%5?chi:1.,2*tau*mod(x*y,5)/5)/(5*(1+4*chi*chi));
     }
     cout<<t<<" "<<I/VOL<<" "<<Q/VOL<<" "<<P/VOL<<" "<<D/VOL<<" "<<U2/VOL<<" "<<center.real()<<" "<<center.imag()<<" "<<insideI/I<<" "<<insideQ/Q<<"\n";
   }
   double f=.2*log(t%4==0||t%4==3?84.79318771573914:35.209983648649875)-.8;
   for(int i=0;i<N;i++)p[i]=2*u[i]-p[i]+.04*(f*u[i]+force[i]);
   u.swap(p);
 }
}
