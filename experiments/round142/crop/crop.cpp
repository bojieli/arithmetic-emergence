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
int main(int argc,char**argv){
 int d,q,a,b,spin,L,phase,outmode;double gamma,clock,amp;
 while(scanf("%d%d%d%d%d%lf%d%lf%lf%d%d",&d,&q,&a,&b,&spin,&gamma,&L,&clock,&amp,&phase,&outmode)==11){
  int W=L*5*d,V=25*W;
  double e=1./d,h=.2*e,k=K*e*e,j=1+K-k,wave=.10*spin;
  vector<Wave> u(V),past(V),rhs(V);
  U psi(25);
  R s(V),B(V),Bp(V),src(V);
  double zeta=0;
  for(int m=0;m<25;m++){
   int x=m/5,y=m%5;
   psi[m]=(q&&y?(sqrt(5.)-1)/4:1.)*root(q?-2*q*x*y:y);
   zeta+=norm(psi[m]);
  }
  for(int w=0;w<W;w++){
   double x=(w-W/2)*h;
   auto [A,da]=profile(x+30,2.5); auto [D,dd]=profile(x-30,2.5);
   double om=hypot(omega,speed*wave),vel=speed*speed*wave/om;
   double Y=x+vel*30/speed,chirp=outmode?-om*om*om/(30*speed*omega*omega):0;
   double f=abs(Y)<18?pow(cos(tau*Y/72),2):0,df=abs(Y)<18?-tau/72*sin(tau*Y/36):0;
   Z wave0=polar(clock,wave*Y+.5*chirp*Y*Y);
   for(int m=0;m<25;m++){
    u[w*25+m].r=wave0*psi[m]*f;
    past[w*25+m].r=wave0*psi[m]*Z(-vel*df,-(om+vel*chirp*Y)*f)/H;
   }
   if(a>=0){u[w*25+5*a].f=amp*A;past[w*25+5*a].f=-amp*speed*da/H;}
   if(b>=0)for(int x=0;x<5;x++){
    int i=25*w+5*x+b;
    u[i].f+=amp*D*root(w-W/2+phase);past[i].f+=amp*speed*dd/H*root(w-W/2+phase);
   }
  }
  for(auto p:{&u,&past}){
   U tmp(V);
   for(int pass=0;pass<24;pass++){
    for(int i=0;i<V;i++){
     Z z{};
     for(int a=-2;a<=2;a++)z+=(*p)[(i+25*a+V)%V].r;
     tmp[i]=.2*z;
    }
    for(int i=0;i<V;i++)(*p)[i].r=tmp[i];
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
  int rad=atoi(argv[1]),passes=atoi(argv[2]),half=atoi(argv[3]);
  if(rad>=0){
   FILE *f=fopen(argv[4],"rb");if(!f)return 6;
   R mask(W),t(W);
   for(int w=0;w<W;w++)mask[w]=abs(w-W/2-45)<=rad*40-passes*half?1:0;
   for(int pass=0;pass<passes;pass++){
    for(int w=0;w<W;w++){
     double z=0;
     for(int l=-half;l<=half;l++)z+=mask[(w+l+W)%W];
     t[w]=z/(1+2*half);
    }
    mask.swap(t);
   }
   for(auto p:{&u,&past})for(int i=0;i<V;i++){
    Z z;
    if(fread(&z,sizeof(Z),1,f)!=1)return 5;
    (*p)[i]={0,0,mask[i/25]*z};
   }
   fclose(f);
  }
  for(int n=rad<0?0:170*d;n<=250*d;n++){
   if(rad<0&&n==170*d){
    FILE *f=fopen(argv[4],"wb");if(!f)return 4;
    for(auto p:{&u,&past})for(auto &z:*p)if(fwrite(&z.r,sizeof(Z),1,f)!=1)return 7;
    fclose(f);
    return 0;
   }
   double g=n%4==0||n%4==3?1:eta,coef=g==1?1+eta:1+1/eta;
   if(rad>=0&&n%(d/2)==0){
    U Rclock(W),Ffield(W);R rho(W),mu(W);
    Sum Q,M,neg,intensity;
    int imax=0;
    for(int w=0;w<W;w++){
     for(int m=0;m<25;m++){
      int i=w*25+m;
      Z pos=u[i].r;
      rho[w]+=n?imag(conj(pos)*past[i].r)/h:-imag(conj(pos)*past[i].r);
      Rclock[w]+=pos*conj(psi[m])/zeta;
      Ffield[w]+=u[i].f/25.;
      mu[w]+=u[i].m/25;
     }
     Q.add(rho[w]); M.add(rho[w]*(w-W/2)*h);neg.add(max(-rho[w],0.));
     intensity.add(norm(Rclock[w]));
     if(norm(Rclock[w])>norm(Rclock[imax]))imax=w;
    }
    double center=clock?M.v/Q.v/h+W/2:W/2;
    if(!clock)imax=W/2;
    int loc=lround(center),ip=int(floor(center));
    Z read=(ip+1-center)*Rclock[ip]+(center-ip)*Rclock[ip+1];
    double enclosed=0,share=0;
    for(int dw=-20*d;dw<=20*d;dw++){
     enclosed+=rho[loc+dw];share+=norm(Rclock[loc+dw]);
    }
    printf("%.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g",n*h,peak,Q.v,clock?neg.v/Q.v:0,clock?M.v/Q.v:0,(imax-W/2)*h,clock?enclosed/Q.v:0,clock?share/intensity.v:0,arg(read),abs(read));
    for(int site:{loc,W/2})for(int rad:{1,2,4}){
     Z I{},A{},B1{};double total=0;
     int m=5*d*rad;
     for(int j=-m;j<m;j++){
      int w=(site+j+W)%W;
      double win=pow(cos(tau*j/(4.*m)),16);
      Z osc=root(W/2-w);
      double p=h*win*norm(Rclock[w]);I+=p*osc;total+=p;
      A+=win*Ffield[w];B1+=win*Ffield[w]*osc;
     }
     Z r=I*A*conj(B1);
     printf(" %.17g %.17g %.17g %.17g %.17g",real(I),imag(I),total,arg(r*r),min(abs(A),abs(B1))*.005/d);
    }
    puts("");
   }
   if(n==250*d)break;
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
   swap(past,u);
  }
 }
}
