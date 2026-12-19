#include <vector>
#include <array>
#include <complex>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <cassert>
#include <algorithm>
using namespace std;
using Z=complex<double>;
const double pi=acos(-1.),K=.20890894205034952,eta=1+.04*(.2*log(84.79318771573914)-.8),g[]={1,eta,eta,1};
double sq(double x){return x*x;}
struct Field {double a=0;Z d{};};
struct Aux {double S=0,B=0,F=0,R=0,lap=0,M=0;Z G{};};
struct Move {int delta;bool conj;};
struct Stats{
 double impulse=0,bonds=0,inside=0,site=0,outside=0,bulk=0,atSource=0;
};
template<int D> struct Box{
 int n,L,N,H,size;
 double h,k,J,C,volume;
 vector<Field>u,p;
 vector<Aux>v;
 vector<double> mass,r2,phi,Q;
 vector<array<Move,4>> steps;
 array<array<Z,4>,5> phase;
 Box(int n,int L,bool fold=true):n(n),L(L),N(5*n*L),H(fold?N/2+1:N),size(round(pow(H,D))),
  h(.2/n),k(3.*K/D),J(3.*((1+K)*n*n-K)/D),C(12*(1+K)*n*n),volume(pow(L,D)),
  u(size),p(size),v(size),mass(size),r2(size),phi(size),Q(size),steps(H){
  assert(N>=10&&N%10==0);
  for(int x=0;x<H;x++)for(int j=0;j<4;j++){
   int s=(j%2?-1:1)*(j<2?1:5),y=(x+s+N)%N;
   bool rev=fold&&y>N/2;
   steps[x][j]={(rev?N-y:y)-x,rev};
   if(x<5)phase[x][j]=polar(1.,2*pi*((x*s)%5)/5.);
  }
  for(int i=0;i<size;i++){
   double m=pow(h,D);
   for(int l=0,j=i;l<D;l++,j/=H){
    int x=j%H;r2[i]+=sq(h*min(x,N-x));if(fold&&x&&x!=N/2)m*=2;
   }
   mass[i]=m;phi[i]=pow(max(0.,1-r2[i]/sq(.35)),4);
  }
  for(int i=0;i<size;i++){
   double d=0;
   links(i,[&](int t,int,int,double w,bool){d+=w*(phi[i]-phi[t]);});
   Q[i]=phi[i]-d/C;
  }
 }
 template<typename Fn> inline void links(int i,Fn fn)const{
  for(int l=0,j=i,m=1;l<D;l++,m*=H,j/=H)
   for(int s=0;s<4;s++){
    Move a=steps[j%H][s];
    fn(i+m*a.delta,l,s,s<2?k:J,l<2&&a.conj);
   }
 }
 inline Z neighbor(int t,int l,int s,int i,bool flip)const{
  Z y=flip?conj(u[t].d):u[t].d;
  return l==1?phase[(i%H)%5][s]*y:y;
 }
 double launch(int kind,double energy){
  double radius=kind==1?.4:.4/sqrt(n);
  for(int i=0;i<size;i++){
   int parity=0;for(int j=i;j;j/=H)parity+=j%H;
   double x=kind?pow(max(0.,1-r2[i]/sq(radius)),4):(i==0);
   u[i].d=x*(kind==2&&parity%2?-1.:1.);
  }
  double E=0;
  for(int i=0;i<size;i++){
   double power=0;
   links(i,[&](int t,int l,int s,double w,bool flip){
    power+=w*norm(u[i].d-neighbor(t,l,s,i,flip));
   });
   E+=mass[i]*power/8;
  }
  double a=sqrt(energy/E);for(auto& z:u)z.d*=a;return a;
 }
 void evolve(int kind,double E,double gamma){
  double init=launch(kind,E),peak=0,work=0,drive=0,work0=0;
  Stats half[2];
  int nt=8*n;
  double tau=0,end=0;
  for(int j=0;j<nt;j++)end+=h/(g[j%4]*g[(j+1)%4]);
  for(int j=0;j<=nt;j++){
   auto& m=half[j<nt/2?0:1];
   double a=g[j%4],b=g[(j+1)%4],q0=0,ua=0,up=0,norm2=0;
   for(int i=0;i<size;i++){
    // Triangle bound is conservative. Check the actual five slots when needed.
    double bound=a*(abs(u[i].a)+abs(u[i].d));
    if(bound>peak){
     for(auto c:array<Z,5>{Z(1,0),polar(1.,2*pi/5),polar(1.,4*pi/5),polar(1.,6*pi/5),polar(1.,8*pi/5)})
      peak=max(peak,a*abs(u[i].a+(u[i].d*c).real()));
    }
    q0+=mass[i]*phi[i]*u[i].a;
    ua+=mass[i]*u[i].a;up+=mass[i]*p[i].a;
    norm2+=mass[i]*sq(u[i].a);
    double lap=0;
    links(i,[&](int t,int,int,double w,bool){lap+=w*(u[i].a-u[t].a);});
    v[i].lap=lap;
    double S=v[i].S=a*(u[i].a-lap/C);
    v[i].B=S/sqrt(1+S*S);
   }
   if(peak>=1){cout<<"failed "<<D<<" "<<n<<" "<<L<<" "<<kind<<" "<<E<<" "<<gamma<<" "<<j<<" "<<init<<" "<<peak<<endl;return;}
   if(j==nt/2||j==nt){
    double grad=0;
    for(int i=0;i<size;i++)grad+=mass[i]*u[i].a*v[i].lap;
    double scale=.032*E;
    auto z=half[j==nt?1:0];
    cout<<"ok "<<D<<" "<<n<<" "<<L<<" "<<kind<<" "<<E<<" "<<gamma<<" "<<j<<" "<<init<<" "<<peak;
    cout<<" "<<z.bonds/(.8*E)<<" "<<z.inside/z.bonds<<" "<<z.site/z.bonds<<" "<<z.outside/z.bonds;
    cout<<" "<<z.bulk/(.8*scale)<<" "<<z.atSource/(.8*scale)<<" "<<up/scale;
    cout<<" "<<(norm2-ua*ua/volume)/sq(scale)<<" "<<grad/sq(scale);
    cout<<" "<<(j==nt?(q0/end-work)/scale:0.)<<" "<<(j==nt?(ua/end-work0)/scale:0.)<<" "<<(up-drive)/scale<<endl;
   }
   if(j==nt)break;
   for(int i=0;i<size;i++){
    double B=0,M=0;
    Z z{};
    links(i,[&](int t,int l,int s,double w,bool flip){
     double ds=v[i].S-v[t].S;
     Z dd=a*(u[i].d-neighbor(t,l,s,i,flip));
     double x=v[i].B+v[t].B;
     B+=w*x*ds;
     z+=w*(gamma*x-1)*dd;
     M+=w*(.5*ds*ds+.25*norm(dd));
    });
    v[i].G=z;v[i].M=M;
    double S=v[i].S;
    v[i].R=gamma*(B+M/pow(1+S*S,1.5))-S*sq(sq(S))/(n*n);
   }
   double xi=1-tau/end;
   for(int i=0;i<size;i++){
    double lap=0;
    links(i,[&](int t,int,int,double w,bool){lap+=w*(v[i].R-v[t].R);});
    double force=v[i].R-lap/C;
    p[i].a+=h*a*(-a*v[i].lap+force);
    p[i].d+=h*a*v[i].G;
    double dt=h*a*mass[i],z=dt*v[i].M;
    m.bonds+=z;
    if(r2[i]<=.01000001)m.inside+=z;
    if(r2[i]>=.16000001)m.outside+=z;
    if(!i){m.site+=z;m.atSource+=dt*force;}
    m.bulk+=dt*force;
    drive+=dt*v[i].R;
    work+=dt*xi*(Q[i]*v[i].R-a*phi[i]*v[i].lap);
    work0+=dt*xi*v[i].R;
   }
   double dt=h/(a*b);tau+=dt;
   for(int i=0;i<size;i++){u[i].a+=dt*p[i].a;u[i].d+=dt*p[i].d;}
  }
 }
};
template<int D> void plan(int maxN){
 for(int n=2;n<=maxN;n*=2)for(int kind=0;kind<3;kind++)Box<D>(n,2).evolve(kind,1e-7,.032);
 if(D<=3)for(int kind=0;kind<3;kind++)Box<D>(4,4).evolve(kind,1e-7,.032);
}
int main(int argc,char**){
 cout<<setprecision(14);
 if(argc>1){for(int k=0;k<3;k++)Box<4>(8,2).evolve(k,1e-7,.032);return 0;}
 plan<2>(32);plan<3>(16);plan<4>(4);
 for(int k=0;k<3;k++){
  Box<3>(4,2).evolve(k,1e-9,.032);
  Box<3>(4,2).evolve(k,1e-7,0);
 }
}
