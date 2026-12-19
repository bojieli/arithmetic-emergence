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
 void run(int a,int b,int d,double g,double amp,double probe,int spin,double phase,int law,double rho){
  double H=1+K-K/(d*d);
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
  for(int n=0;n<=16*d;n++){
   if(n==1||n==2*d||n==4*d||n==8*d||n==16*d){
    Z out[5]={};double neutral[5]={};
    for(int i=0;i<N;i++){
     out[i%5]+=R[i]*conj(psi[i])*5./(c*norm2);
     neutral[i%5]+=m[i]/25;
    }
    double line[15]={};
    for(int i=0;i<5;i++){line[i]=neutral[i];line[i+5]=out[i].real();line[i+10]=out[i].imag();}
    fwrite(line,8,15,stdout);
   }
   if(n==16*d)break;
   for(int i=0;i<N;i++){
    s[i]=m[i]-lap(m,i)/C;
    S[i]=s[i]/hypot(1.,s[i]);
   }
   double f=slope(n);
   for(int i=0;i<N;i++){
    Z lf=0,lr=0,rf=0,rr=0;
    double grad=0,j0=0;
    for(int l=0;l<6;l++){
     auto &e=nei[i][l];
     int j=e.j,h=l<3?-1:1;
     bool axial=(l%3==2);
     Z df=F[i]-e.a*F[j]*(axial?polar(1.,rho*h):Z(1,0)),dr=R[i]-e.b*R[j];
     Z du=c*(psi[i]-e.b*psi[j])+dr;
     Z d4=axial?F[i]-polar(1.,-4*rho*h)*F[j]:df;
     Z d5=axial?(1.-polar(1.,5*rho*h))*F[i]:Z();
     lf+=k*df+H*d5;lr+=k*dr;
     double ds=s[i]-s[j],t=S[i]+S[j];
     rf+=k*t*(law==2?(4.*df+d4)/5.:df)+(law==0?H*2.*S[i]*d5:Z());
     rr+=k*t*du;
     grad+=k*((law==2?(4*norm(df)+norm(d4))/5:norm(df))+norm(du)+2*ds*ds)+(law==0?H*norm(d5):0.);
     j0+=k*t*ds;
    }
    Fp[i]=2.*F[i]-Fp[i]+.04*(f*F[i]-lf+g*rf);
    Rp[i]=2.*R[i]-Rp[i]+.04*(f*R[i]-lr+g*rr);
    g0[i]=g*(j0+.25*grad/pow(hypot(1.,s[i]),3))-eps*eps*eps*eps*s[i]*s[i]*s[i]*s[i];
   }
   for(int i=0;i<N;i++)mp[i]=2*m[i]-mp[i]+.04*(f*m[i]-lap(m,i)+g0[i]-lap(g0,i)/C);
   swap(m,mp);swap(F,Fp);swap(R,Rp);
   Z cc=(2+.04*(f-lam))*c-cp;
   cp=c;c=cc;
  }
 }
};
int main(){
 Model m(1);
 int a,b,d,law,offset,end;double g,probe;
 while(scanf("%d%d%d%d%d%lf%lf%d",&a,&b,&d,&law,&offset,&g,&probe,&end)==8)
  m.run(a,b,d,g,.1,probe,1,0,law,delta*offset/(10*d));
}
