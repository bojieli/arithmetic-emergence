#include <array>
#include <algorithm>
#include <vector>
#include <complex>
#include <cmath>
#include <cstdio>
using namespace std;
using Z=complex<double>;
using R=vector<double>;
using U=vector<Z>;
const double K=.20890894205034952,C=12*(1+K),tau=2*acos(-1.),delta=tau/6;
const double eta=1+.04*(.2*log(84.79318771573914)-.8),H=pow(.5+.5/eta,2);
const double speed=sqrt(H*(1+eta*eta)*.5*(1+K)),gap=3-sqrt(3.);
const double omega=sqrt(gap*K*H*.5*(1+eta*eta));
int rem(int x){return (x%6+6)%6;}
Z root(int z){return polar(1.,delta*rem(z));}
pair<double,double> profile(double x,double width){
 if(abs(x)>=width)return {0,0};
 double a=tau/(4*width),r=a*x;
 return {pow(cos(r),16),-16*a*sin(r)*pow(cos(r),15)};
}
struct Wave{double m=0;Z f{},r{};};
struct Sum{
 double v=0,c=0;
 void add(double x){double z=x-c,y=v+z;c=(y-v)-z;v=y;}
};
int main(){
 int d,q=1,a,b,spin=1,L=120,outmode=1;
 double gamma,clock=.15,amp=3,alpha,beta;
 while(scanf("%d%d%d%lf%lf%lf",&d,&a,&b,&gamma,&alpha,&beta)==6){
  int W=L*6*d,V=36*W;
  double e=1./d,h=e/6,k=K*e*e,j=1+K-k,wave=.10*spin;
  vector<Wave> u(V),past(V),rhs(V);
  U psi(36);
  R s(V),B(V),Bp(V),src(V);
  double zeta=0;
  for(int m=0;m<36;m++){
   int x=m/6,y=m%6;
   psi[m]=(q&&y%3?(sqrt(3.)-1)/2:1.)*root(q?-2*q*x*y:y);
   zeta+=norm(psi[m]);
  }
  for(int w=0;w<W;w++){
   double x=(w-W/2)*h;
   auto [A,da]=profile(x+30,2.5); auto [D,dd]=profile(x-30,2.5);
   double om=hypot(omega,speed*wave),vel=speed*speed*wave/om;
   double Y=x+vel*30/speed,chirp=outmode?-om*om*om/(30*speed*omega*omega):0;
   double f=abs(Y)<19.5?pow(cos(tau*Y/78),2):0,df=abs(Y)<19.5?-tau/78*sin(tau*Y/39):0;
   Z wave0=polar(clock,wave*Y+.5*chirp*Y*Y);
   for(int m=0;m<36;m++){
    u[w*36+m].r=wave0*psi[m]*f;
    past[w*36+m].r=wave0*psi[m]*Z(-vel*df,-(om+vel*chirp*Y)*f)/H;
   }
   if(a>=0){u[w*36+6*a].f=amp*A*polar(1.,alpha);past[w*36+6*a].f=-amp*speed*da/H*polar(1.,alpha);}
   if(b>=0)for(int x=0;x<6;x++){
    int i=36*w+6*x+b;
    u[i].f+=amp*D*root(w-W/2)*polar(1.,beta);past[i].f+=amp*speed*dd/H*root(w-W/2)*polar(1.,beta);
   }
  }
  for(auto p:{&u,&past}){
   U tmp(V);
   for(int pass=0;pass<3*d;pass++){
    for(int i=0;i<V;i++){
     Z z{};
     for(int a=-2-pass%2;a<=3-pass%2;a++)z+=(*p)[(i+36*a+V)%V].r;
     tmp[i]=z/6.;
    }
    for(int i=0;i<V;i++)(*p)[i].r=tmp[i];
   }
  }
  auto idx=[&](int w,int off){return ((w+off+W)%W)*36;};
  auto lap=[&](const R&v,int i){
   int m=i%36,x=m/6,y=m%6,w=i/36;
   double center=v[i],dif=0;
   for(int r:{-1,1})dif+=3*center-v[w*36+6*rem(x+r)+y]-v[w*36+6*x+rem(y+r)]-v[idx(w,r)+m];
   return k*dif+j*(2*center-v[idx(w,6)+m]-v[idx(w,-6)+m]);
  };
  double peak=0;
  for(int n=0;n<=192*d;n++){
   double g=n%4==0||n%4==3?1:eta,coef=g==1?1+eta:1+1/eta;
   if(n>=28*6*d && n%(3*d)==0){
    auto sample=[&](int N){
     R hker(1,1);
     for(int l=0;l<N;l++){
      R next(hker.size()+5);
      for(int j=0;j<int(hker.size());j++)for(int q=0;q<6;q++)next[j+q]+=hker[j]/6;
      hker.swap(next);
     }
     Z I{},V{},A{},D{};double E=0;
     for(int j=0;j<int(hker.size());j++){
      int l=j-int(hker.size())/2,w=W/2+l;
      Z c{},f{};double m=0;
      for(int x=0;x<36;x++){
       int i=w*36+x;
       c+=u[i].r*conj(psi[x])/zeta;
       f+=u[i].f/36.;m+=u[i].m/36.;
      }
      E+=hker[j]*norm(c); I+=hker[j]*norm(c)*root(-l);
      A+=hker[j]*f;D+=hker[j]*f*root(-l);V+=hker[j]*m*root(-l);
     }
     printf(" %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g",E,real(I)/E,imag(I)/E,real(V),imag(V),real(A),imag(A),real(D),imag(D));
    };
    printf("%.17g %.17g",n*h,peak);sample(2*d);puts("");
   }
   if(n==192*d)break;
   R neutral(V);
   for(int i=0;i<V;i++)neutral[i]=u[i].m;
   for(int i=0;i<V;i++){
    s[i]=neutral[i]-lap(neutral,i)/C;
    double t=1/sqrt(1+s[i]*s[i]);B[i]=t*s[i];Bp[i]=t*t*t;
    rhs[i]={};src[i]=-pow(e,4)*s[i]*pow(s[i]*s[i],2);
    peak=max(peak,e*(abs(neutral[i])+abs(u[i].f)+abs(u[i].r)));
   }
   if(peak>=1)return 3;
   auto edge=[&](int i,int l,Z t,Z t2,double bare,double bond){
    double dm=u[i].m-u[l].m,ds=s[i]-s[l];
    Z df=u[i].f-t*u[l].f,dr=u[i].r-t2*u[l].r;
    Z dc=dr;
    double strength=gamma*bond*(B[i]+B[l]),den=.5*gamma*bond*(ds*ds+.5*(norm(df)+norm(dc)));
    src[i]+=strength*ds+Bp[i]*den;src[l]+=-strength*ds+Bp[l]*den;
    rhs[i].m-=bare*dm;rhs[l].m+=bare*dm;
    Z ff=(strength-bare)*df,r2=strength*dc-bare*dr;
    rhs[i].f+=ff;rhs[l].f-=conj(t)*ff;
    rhs[i].r+=r2;rhs[l].r-=conj(t2)*r2;
   };
   Z t[6],t2[6];for(int x=0;x<6;x++){t[x]=root(q*x);t2[x]=root(2*q*x);}
   for(int w=0;w<W;w++)for(int m=0;m<36;m++){
    int i=w*36+m,x=m/6,y=m%6;
    edge(i,w*36+6*((x+1)%6)+y,1,1,k,k);
    edge(i,w*36+6*x+(y+1)%6,t[x],t2[x],k,k);
    edge(i,idx(w,1)+m,1,1,k,5*k/6);
    edge(i,idx(w,5)+m,1,1,0,k/6);
    int l=idx(w,6)+m;
    Z df=j*(u[i].f-u[l].f),dr=j*(u[i].r-u[l].r);double dm=j*(u[i].m-u[l].m);
    rhs[i].m-=dm;rhs[l].m+=dm;rhs[i].f-=df;rhs[l].f+=df;rhs[i].r-=dr;rhs[l].r+=dr;
   }
   double a0=n?coef:eta,a1=n?-1:h,step=(n?1.:.5)/36;
   for(int i=0;i<V;i++){
    auto &x=u[i],&p=past[i],&r=rhs[i];
    p={a0*x.m+a1*p.m+step*(r.m+src[i]-lap(src,i)/C),a0*x.f+a1*p.f+step*r.f,a0*x.r+a1*p.r+step*r.r};
   }
   swap(past,u);
  }
 }
}
