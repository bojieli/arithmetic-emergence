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
const double K=.20890894205034952,C=12*(1+K),tau=2*acos(-1.),delta=tau/7;
const double eta=1+.04*(.2*log(84.79318771573914)-.8),H=pow(.5+.5/eta,2);
const double speed=sqrt(H*(1+eta*eta)*.5*(1+K)),gap=1.2751294694326845;
const double omega=sqrt(gap*K*H*.5*(1+eta*eta));
int rem(int x){return (x%7+7)%7;}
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
 int mask,reuse,d,q=1,a,b,spin=1,L=120,outmode=1;
 double gamma,clock=.15,amp=3,alpha,beta;
 while(scanf("%d%d%d%lf%lf%lf%d%d",&d,&a,&b,&gamma,&alpha,&beta,&mask,&reuse)==8){
  int W=L*7*d,V=49*W;
  double e=1./d,h=e/7,k=K*e*e,j=1+K-k,wave=.10*spin;
  vector<Wave> u(V),past(V),rhs(V);
  U psi(49);
  R s(V),B(V),Bp(V),src(V);
  double zeta=0;
  for(int m=0;m<49;m++){
   int x=m/7,y=m%7;
   const double v[]={1.,.3624352652825158,.14888804105721784,.3115523497122332};
   psi[m]=v[min(y,7-y)]*root(-2*x*y);
   zeta+=norm(psi[m]);
  }
  for(int w=0;w<W;w++){
   double x=(w-W/2)*h;

   double om=hypot(omega,speed*wave),vel=speed*speed*wave/om;
   double Y=x+vel*30/speed,chirp=outmode?-om*om*om/(30*speed*omega*omega):0;
   double f=abs(Y)<19.5?pow(cos(tau*Y/78),2):0,df=abs(Y)<19.5?-tau/78*sin(tau*Y/39):0;
   Z wave0=polar(clock,wave*Y+.5*chirp*Y*Y);
   for(int m=0;m<49;m++){
    u[w*49+m].r=wave0*psi[m]*f;
    past[w*49+m].r=wave0*psi[m]*Z(-vel*df,-(om+vel*chirp*Y)*f)/H;
   }
   for(int r=0;r<2;r++){
    int Aidx=r?rem(-a):a,l=r&&!reuse?2:0,k=r&&!reuse?6:1;
    double dist=30+246*h*r;
    auto [A,da]=profile(x+dist,2.5); auto [D,dd]=profile(x-dist,2.5);
    if(mask&(1<<(2*r))){
     int i=49*w+7*Aidx;Z v=amp*root(l*(w-W/2))*polar(1.,alpha);
     u[i].f+=v*A;past[i].f-=v*speed*da/H;
    }
    if(mask&(2<<(2*r)))for(int x=0;x<7;x++){
     int i=49*w+7*x+b;Z v=amp*root(k*(w-W/2))*polar(1.,beta);
     u[i].f+=v*D;past[i].f+=v*speed*dd/H;
    }
   }
  }
  for(auto p:{&u,&past}){
   U tmp(V);
   for(int pass=0;pass<3*d;pass++){
    for(int i=0;i<V;i++){
     Z z{};
     for(int a=-3;a<=3;a++)z+=(*p)[(i+49*a+V)%V].r;
     tmp[i]=z/7.;
    }
    for(int i=0;i<V;i++)(*p)[i].r=tmp[i];
   }
  }
  auto idx=[&](int w,int off){return ((w+off+W)%W)*49;};
  auto lap=[&](const R&v,int i){
   int m=i%49,x=m/7,y=m%7,w=i/49;
   double center=v[i],dif=0;
   for(int r:{-1,1})dif+=3*center-v[w*49+7*rem(x+r)+y]-v[w*49+7*x+rem(y+r)]-v[idx(w,r)+m];
   return k*dif+j*(2*center-v[idx(w,7)+m]-v[idx(w,-7)+m]);
  };
  double peak=0;
  for(int n=0;n<=280*d;n++){
   double g=n%4==0||n%4==3?1:eta,coef=g==1?1+eta:1+1/eta;
   if(n>=26*7*d && n%4==0){
    R hker(1,1);
    for(int l=0;l<2*d;l++){
     R next(hker.size()+6);
     for(int j=0;j<int(hker.size());j++)for(int q=0;q<7;q++)next[j+q]+=hker[j]/7;
     hker.swap(next);
    }
    Z I[7]{},V1[7]{},F[7]{};double E=0;
    Sum Q,powTotal,inside,Qin,X;
    for(int w=0;w<W;w++){
     Z c{},f{};double m=0,rho=0;
     for(int x=0;x<49;x++){
      int i=w*49+x;
      c+=u[i].r*conj(psi[x])/zeta;
      f+=u[i].f/49.;m+=u[i].m/49.;
      rho+=imag(conj(u[i].r)*past[i].r)/h;
     }
     int l=w-W/2;
     Q.add(rho);powTotal.add(norm(c));X.add(rho*l*h);
     if(abs(l)<=4*7*d){inside.add(norm(c));Qin.add(rho);}
     if(abs(l)>6*d)continue;
     double weight=hker[l+6*d];
     E+=weight*norm(c);
     for(int r=0;r<7;r++){
      Z o=weight*root(-l*r);I[r]+=norm(c)*o;V1[r]+=m*o;F[r]+=f*o;
     }
    }
    printf("%.17g %.17g %.17g %.17g %.17g %.17g %.17g",n*h,peak,Q.v,X.v/Q.v,Qin.v/Q.v,inside.v/powTotal.v,E);
    for(int r=0;r<7;r++)for(Z v:{I[r]/E,V1[r],F[r]})printf(" %.17g %.17g",real(v),imag(v));
    puts("");
   }
   if(n==280*d)break;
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
   Z t[7],t2[7];for(int x=0;x<7;x++){t[x]=root(q*x);t2[x]=root(2*q*x);}
   for(int w=0;w<W;w++)for(int m=0;m<49;m++){
    int i=w*49+m,x=m/7,y=m%7;
    edge(i,w*49+7*((x+1)%7)+y,1,1,k,k);
    edge(i,w*49+7*x+(y+1)%7,t[x],t2[x],k,k);
    edge(i,idx(w,1)+m,1,1,k,6*k/7);
    edge(i,idx(w,6)+m,1,1,0,k/7);
    int l=idx(w,7)+m;
    Z df=j*(u[i].f-u[l].f),dr=j*(u[i].r-u[l].r);double dm=j*(u[i].m-u[l].m);
    rhs[i].m-=dm;rhs[l].m+=dm;rhs[i].f-=df;rhs[l].f+=df;rhs[i].r-=dr;rhs[l].r+=dr;
   }
   double a0=n?coef:eta,a1=n?-1:h,step=(n?1.:.5)/49;
   for(int i=0;i<V;i++){
    auto &x=u[i],&p=past[i],&r=rhs[i];
    p={a0*x.m+a1*p.m+step*(r.m+src[i]-lap(src,i)/C),a0*x.f+a1*p.f+step*r.f,a0*x.r+a1*p.r+step*r.r};
   }
   swap(past,u);
  }
 }
}
