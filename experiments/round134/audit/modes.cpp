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
const double K=.20890894205034952,C=12*(1+K),tau=2*acos(-1.),delta=tau/5;
const double eta=1+.04*(.2*log(84.79318771573914)-.8),H=pow(.5+.5/eta,2);
const double speed=sqrt(H*(1+eta*eta)*.5*(1+K)),gap=(5-sqrt(5.))/2;
const double omega=sqrt(gap*K*H*.5*(1+eta*eta));
int rem(int x){return (x%5+5)%5;}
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
struct Projection{
 array<Sum,5>group{};
 void add(int n,double v){group[rem(n)].add(v);}
 Z get(double h){
  double a=group[1].v+group[4].v,b=group[2].v+group[3].v;
  return h*Z((group[0].v-.5*b)+cos(delta)*(a-b),sin(delta)*(group[4].v-group[1].v)+sin(2*delta)*(group[3].v-group[2].v));
 }
};
int main(){
 int d,q,a,b,spin,L,phase,outmode;double gamma,clock,amp;
 while(scanf("%d%d%d%d%d%lf%d%lf%lf%d%d",&d,&q,&a,&b,&spin,&gamma,&L,&clock,&amp,&phase,&outmode)==11){
  int W=L*5*d,V=25*W;
  double e=1./d,h=.2*e,k=K*e*e,j=1+K-k,wave=.22*spin;
  vector<Wave> u(V),past(V),rhs(V);
  U c(W),prev(W),psi(25);
  R s(V),B(V),Bp(V),src(V);
  double zeta=0;
  for(int m=0;m<25;m++){
   int x=m/5,y=m%5;
   psi[m]=(q&&y?(sqrt(5.)-1)/4:1.)*root(q?-2*q*x*y:y);
   zeta+=norm(psi[m]);
  }
  for(int w=0;w<W;w++){
   double x=(w-W/2)*h;
   auto [A,da]=profile(x+5,2.5);auto [D,dd]=profile(x-5,2.5);auto [R0,dc]=profile(x,2);
   c[w]=polar(clock*R0,wave*x);
   prev[w]=Z(0,-hypot(omega,speed*wave)/H)*c[w];
   if(a>=0){u[w*25+5*a].f=amp*A;past[w*25+5*a].f=-amp*speed*da/H;}
   if(b>=0)for(int x=0;x<5;x++){
    int i=25*w+5*x+b;
    u[i].f+=amp*D*root(w-W/2+phase);past[i].f+=amp*speed*dd/H*root(w-W/2+phase);
   }
  }
  auto idx=[&](int w,int off){return ((w+off+W)%W)*25;};
  auto lap=[&](const R&v,int i){
   int m=i%25,x=m/5,y=m%5,w=i/25;
   double center=v[i],dif=0;
   for(int r:{-1,1})dif+=3*center-v[w*25+5*rem(x+r)+y]-v[w*25+5*x+rem(y+r)]-v[idx(w,r)+m];
   return k*dif+j*(2*center-v[idx(w,5)+m]-v[idx(w,-5)+m]);
  };
  double peak=0;
  for(int n=0;n<=40*d;n++){
   double g=n%4==0||n%4==3?1:eta,coef=g==1?1+eta:1+1/eta;
   if(outmode){
    for(int i=0;i<V;i++)for(int z=0;z<5;z++){
     double val=(u[i].m+real(u[i].f*root(z)+(u[i].r+c[i/25]*psi[i%25])*root(2*z)))/g;
     fwrite(&val,sizeof(double),1,stdout);
    }
    if(n==1)break;
   }
   if(!outmode&&(n==0||n==12*d||n==24*d||n==32*d||n==40*d)){
    Projection mean,free,deltaC;
    Sum mass,pos;
    for(int w=0;w<W;w++){
     Z z=0.;double v=0;
     for(int m=0;m<25;m++){z+=u[25*w+m].r*conj(psi[m]);v+=u[25*w+m].m;}
     z/=zeta;double dif=(2*real(z*conj(c[w]))+norm(z))/(g*g),base=norm(c[w])/g/g;
     int at=w-W/2;
     mean.add(at,v/25/g);free.add(at,base);deltaC.add(at,dif);
     mass.add(h*(base+dif));pos.add(h*h*at*(base+dif));
    }
    Z a1=mean.get(h/20),a2=free.get(h/20),a3=deltaC.get(h/20);
    printf("%d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n",n,a1.real(),a1.imag(),a2.real(),a2.imag(),a3.real(),a3.imag(),mass.v,mass.v>1e-15?pos.v/mass.v:0,peak);
   }
   if(n==40*d)break;
   R neutral(V);
   for(int i=0;i<V;i++)neutral[i]=u[i].m;
   for(int i=0;i<V;i++){
    s[i]=neutral[i]-lap(neutral,i)/C;
    double t=1/sqrt(1+s[i]*s[i]);B[i]=t*s[i];Bp[i]=t*t*t;
    rhs[i]={};src[i]=-pow(e,4)*s[i]*pow(s[i]*s[i],2);
    peak=max(peak,e*(abs(neutral[i])+abs(u[i].f)+abs(u[i].r+c[i/25]*psi[i%25])));
   }
   if(peak>=1)return 3;
   auto edge=[&](int i,int l,Z t,Z t2,double bare,double bond){
    double dm=u[i].m-u[l].m,ds=s[i]-s[l];
    Z df=u[i].f-t*u[l].f,dr=u[i].r-t2*u[l].r;
    Z dc=dr+(c[i/25]*psi[i%25]-t2*c[l/25]*psi[l%25]);
    double strength=gamma*bond*(B[i]+B[l]),den=.5*gamma*bond*(ds*ds+.5*(norm(df)+norm(dc)));
    src[i]+=strength*ds+Bp[i]*den;src[l]+=-strength*ds+Bp[l]*den;
    rhs[i].m-=bare*dm;rhs[l].m+=bare*dm;
    Z ff=(strength-bare)*df,r2=strength*dc-bare*dr;
    rhs[i].f+=ff;rhs[l].f-=conj(t)*ff;
    rhs[i].r+=r2;rhs[l].r-=conj(t2)*r2;
   };
   Z t[5],t2[5];for(int x=0;x<5;x++){t[x]=root(q*x);t2[x]=root(2*q*x);}
   for(int w=0;w<W;w++)for(int m=0;m<25;m++){
    int i=w*25+m,x=m/5,y=m%5;
    edge(i,w*25+5*((x+1)%5)+y,1,1,k,k);
    edge(i,w*25+5*x+(y+1)%5,t[x],t2[x],k,k);
    edge(i,idx(w,1)+m,1,1,k,.8*k);
    edge(i,idx(w,4)+m,1,1,0,.2*k);
    int l=idx(w,5)+m;
    Z df=j*(u[i].f-u[l].f),dr=j*(u[i].r-u[l].r);double dm=j*(u[i].m-u[l].m);
    rhs[i].m-=dm;rhs[l].m+=dm;rhs[i].f-=df;rhs[l].f+=df;rhs[i].r-=dr;rhs[l].r+=dr;
   }
   double a0=n?coef:eta,a1=n?-1:h,step=n?.04:.02;
   for(int i=0;i<V;i++){
    auto &x=u[i],&p=past[i],&r=rhs[i];
    p={a0*x.m+a1*p.m+step*(r.m+src[i]-lap(src,i)/C),a0*x.f+a1*p.f+step*r.f,a0*x.r+a1*p.r+step*r.r};
   }
   for(int w=0;w<W;w++){
    Z F=-k*((gap+2)*c[w]-c[(w+1)%W]-c[(w+W-1)%W])-j*(2.*c[w]-c[(w+5)%W]-c[(w+W-5)%W]);
    prev[w]=a0*c[w]+a1*prev[w]+step*F;
   }
   swap(prev,c);swap(past,u);
  }
 }
}
