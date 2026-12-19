#include <algorithm>
#include <cstdio>
#include <cmath>
#include <complex>
#include <array>
using namespace std;
constexpr int N=125;
using Z=complex<double>;
using V=array<double,N>;
using W=array<Z,N>;
const double delta=2*acos(-1.)/5,K=.20890894205034952,C=12*(1+K);
int mod(int n){return (n%5+5)%5;}
int id(int x,int y,int w){return mod(x)*25+mod(y)*5+mod(w);}
double slope(int n){return .2*log((n%4==0||n%4==3)?84.79318771573914:35.209983648649875)-.8;}
struct Model{
 int q;
 struct Link{int j;Z a,b;};
 array<array<Link,6>,N> nei;
 W psi;
 double norm2=0;
 Model(int twist):q(twist){
  for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++){
   int i=id(x,y,w);
   double chi=q&&y?(sqrt(5.)-1)/4:1;
   psi[i]=polar(chi,delta*mod(q?(-2*q*x*y):y));
   norm2+=norm(psi[i]);
   int m=0;
   for(int h:{-1,1}){
    nei[i][m++]={id(x+h,y,w),1,1};
    nei[i][m++]={id(x,y+h,w),polar(1.,delta*mod(h*x*q)),polar(1.,delta*mod(2*h*x*q))};
    nei[i][m++]={id(x,y,w+h),1,1};
   }
  }
 }
 void run(int a,int b,int d,double g,double amp,double probe,int spin,double phase,int mode){
  bool approx=mode==1;
  double eps=1./d,k=K*eps*eps,lam=k*(5-sqrt(5.))/2;
  double a0=1,b0=0,c0=0,d0=1;
  for(int n=0;n<4;n++){
   double f=2+.04*(slope(n)-lam),u=f*a0-c0,v=f*b0-d0;
   c0=a0;d0=b0;a0=u;b0=v;
  }
  Z c=polar(probe,phase),cp=c*(polar(1.,spin*acos((a0+d0)/2))-a0)/b0;
  W F{},Fp{},R{},Rp{};
  V m{},mp{},s,S,g0;
  auto lap=[&](const V& u,int i){double sum=0;for(auto &e:nei[i])sum+=u[i]-u[e.j];return k*sum;};
  for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++)
   F[id(x,y,w)]=Fp[id(x,y,w)]=amp*(double(x==a&&y==0)+(y==b?polar(1.,delta*w):Z()));
  for(int n=0;n<=32*d;n++){
   if(n==1||n==2*d||n==4*d||n==8*d||n==16*d||n==32*d){
    Z out[5]={};double neutral[5]={};
    for(int i=0;i<N;i++){
     out[i%5]+=R[i]*conj(psi[i])*5./(c*norm2);
     neutral[i%5]+=m[i]/25;
    }
    double line[15]={};
    for(int i=0;i<5;i++){line[i]=neutral[i];line[i+5]=out[i].real();line[i+10]=out[i].imag();}
    fwrite(line,8,15,stdout);
   }
   if(n==32*d)break;
   for(int i=0;i<N;i++){
    s[i]=m[i]-lap(m,i)/C;
    S[i]=approx?s[i]:s[i]/hypot(1.,s[i]);
   }
   double f=slope(n);
   for(int i=0;i<N;i++){
    Z lf=0,lr=0,rf=0,rr=0;
    double grad=0,j0=0;
    for(auto &e:nei[i]){
     int j=e.j;
     Z df=F[i]-e.a*F[j],dr=R[i]-e.b*R[j];
     Z du=c*(psi[i]-e.b*psi[j])+(approx?Z():dr);
     lf+=df;lr+=dr;
     double ds=s[i]-s[j],h=S[i]+S[j];
     rf+=h*df;rr+=h*du;
     grad+=norm(df)+(approx?0.:norm(du)+2*ds*ds);
     j0+=h*ds;
    }
    Fp[i]=2.*F[i]-Fp[i]+.04*(f*F[i]-k*lf+(approx?Z():g*k*rf));
    Rp[i]=2.*R[i]-Rp[i]+.04*(f*R[i]-k*lr+g*k*rr);
    g0[i]=approx?g*k*grad*.25:g*k*(j0+.25*grad/pow(hypot(1.,s[i]),3))-(mode==2?0.:eps*eps*eps*eps*s[i]*s[i]*s[i]*s[i]*s[i]);
   }
   for(int i=0;i<N;i++)mp[i]=2*m[i]-mp[i]+.04*(f*m[i]-lap(m,i)+g0[i]-lap(g0,i)/C);
   swap(m,mp);swap(F,Fp);swap(R,Rp);
   Z cc=(2+.04*(f-lam))*c-cp;
   cp=c;c=cc;
  }
 }
};
int main(){
 int q,rows;
 while(scanf("%d%d",&q,&rows)==2){
  Model m(q);
  for(int i=0;i<rows;i++){
   int a,b,d,spin;double g,amp,probe,phase,bias,beta;
   if(scanf("%d%d%d%lf%lf%lf%d%lf%lf%lf",&a,&b,&d,&g,&amp,&probe,&spin,&phase,&bias,&beta)!=10||bias||beta!=1||!probe)return 1;
   for(int approx:{0,1,2})m.run(a,b,d,g,amp,probe,spin,phase,approx);
  }
 }
}
