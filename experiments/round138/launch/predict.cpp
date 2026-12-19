#include <cmath>
#include <complex>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
using Z=complex<double>;
const double K=.20890894205034952,eta=1+.04*(.2*log(84.79318771573914)-.8),g[]={1,eta,eta,1};
const double tau=2*acos(-1.);
int main(){
 int d;double p1,p2;
 while(scanf("%d %lf %lf",&d,&p1,&p2)==3){
  double h=.2/d,H=1+K-K/(d*d);
  for(int mode=0;mode<=2;mode++){
   double num[241]={},den[241]={},frac=0;
   for(int ch=0;ch<2;ch++){
    double b=ch?p2:p1,mask=ch?K*(5-sqrt(5.))/2:.215918257142069532;
    auto eig=[&](double p){return mask+4*K*pow(sin(p*h/2),2)+4*H*d*d*pow(sin(5*p*h/2),2);};
    auto quad=[&](double p){
     double lam=eig(p);
     auto step=[&](double a,double t){
      for(int n=0;n<4;n++){
       double s=g[n],z=g[(n+1)%4];
       t-=(n?.2:.1)/d*s*s*lam*a;
       a+=h*t/(s*z);
      }
      t-=.5*h*lam*a;return Z(a,t);
     };
     Z x=step(1,0),y=step(0,1);double ct=.5*(x.real()+y.imag());
     return Z(.5*(y.imag()-x.real()),-sqrt(1-ct*ct))/y.real();
    };
    // Independent discrete cosine transform centered about the carrier.
    // Large periodic extension, real even spatial profile, frequencies relative to b.
    int N=mode?int(384/h):1;
    double power=0;
    for(int m=0;m<=N/2;m++){
     double X=m*tau/N,w=1;
     if(mode){
      for(int i=1;i<int(64/h);i++)w+=2*pow(1-pow(i*h/64,2),4)*cos(X*i);
      w*=w;power+=w*((m&&m<N/2)?2:1);
     }
     if(w<1e-18*power)continue;
     for(int sign:{-1,1}){
      if(sign<0&&(m==0||m==N/2))continue;
      double p=b+sign*X/h,l=eig(p),lp=2*h*K*sin(p*h)+10*h*H*d*d*sin(5*p*h);
      Z u=1,v=quad(mode==2?p:b),du=0,dv=0;
      if(mode==2)dv=(quad(p+1e-5)-quad(p-1e-5))/2e-5;
      for(int n=0;n<=240*d;n++){
       if(n%d==0){num[n/d]-=w*imag(conj(u)*du);den[n/d]+=w*norm(u);}
       double s=g[n%4],z=g[(n+1)%4],f=(n?h:.5*h)*s*s;
       v-=f*l*u;dv-=f*(l*du+lp*u);
       u+=h*v/(s*z);du+=h*dv/(s*z);
      }
     }
    }
   }
   for(int j=0;j<=240;j++)printf("%.17g ",num[j]/den[j]);puts("");
  }
 }
}
