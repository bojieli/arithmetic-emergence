// Sum all AAB triples. No nonlinear integration.
#include "params.h"
#include <cmath>
#include <vector>
#include <complex>
#include <algorithm>
using Z=std::complex<double>;
using namespace std;
struct Mode{double l,D,T,th;Z X[4],q,p,w;};
void predict(Run r){
 double n2=r.n*r.n,h=.2/r.n,step=2*acos(-1.)/r.N,k0=.20890894205034952,K=k0/n2,H=1+k0-K;
 double f0=r.on*(.2*log(84.79318771573914)-.8),f1=-f0/(1+.04*f0);
 double a=2/(2+.04*f0),b=2-a,c=1/(a*a),d=1/(a*b),l=1/(b*b),t=c+2*d+l;
 double u=.5*c,v=u+d,ha=t*t/6-u*(t-u),hb=t*t/6-v*(t-v);
 double aa=t/3-.5*(2*d+l),bb=t/3-.5*l,ab=2*t/3-(2*d+l);
 double pot=.5*n2*(a*a*a+b*b*b),hess=2*n2*(ha*a*a*a+hb*b*b*b);
 double grad=n2*n2*(2*aa*pow(a,5)+2*bb*pow(b,5)+ab*(a*a*b*b*b+a*a*a*b*b));
 int J=r.J,W=2*J+1;
 vector<Mode> first(W*W),second(W*W);
 double scale=0;
 for(int j=-J;j<=J;j++)scale+=exp(-.5*pow(step*r.s*j,2));
 for(int z=0;z<2;z++)
 for(int j=-J;j<=J;j++) for(int k=-J;k<=J;k++){
   int central=z?-2*r.k:r.k;
   double x=step*(central+j),y=step*(central+k);
   Mode &m=(z?second:first)[(j+J)*W+k+J];
   auto sym=[=](int i){return 4-2*cos(i*x)-2*cos(i*y);};
   m.l=K*sym(1)+H*sym(5);
   m.D=r.blend?K*(.8*sym(1)+.2*sym(4)):m.l;
   m.T=1-m.l/(12*(1+k0));
   double A=1,B=0,C=0,D=1;
   for(double f:{f0,f1,f1,f0}){
     double t=2+.04*(f-m.l),g=t*A-C,w=t*B-D;
     C=A;D=B;A=g;B=w;
   }
   m.th=acos(.5*(A+D));
   Z prev=(polar(1.,-m.th)-A)/B;
   m.p=a*(1.-prev)/h;m.q=(1.+prev)/(2*a);
   Z X=1.;
   for(int i=0;i<4;i++){
      m.X[i]=X;
      Z next=(2+.04*((i==0||i==3?f0:f1)-m.l))*X-prev;
      prev=X;X=next;
   }
   m.w=polar(r.eps*exp(-.5*pow(step*r.s,2)*(j*j+k*k))/(scale*scale),
       (z?r.phi:0.)-step*(j*(z?r.bx:r.ax)+k*(z?r.by:r.ay)));
 }
 long double sums[8][3]={};
 for(int i=0;i<W*W;i++){
   int x=i/W-J,y=i%W-J;
   const Mode &A=first[i];
   for(int j=max(-J,-J-x);j<=min(J,J-x);j++)
   for(int k=max(-J,-J-y);k<=min(J,J-y);k++){
      int idx=(j+J)*W+(k+J);if(idx<i)continue;
      const Mode &B=first[idx],&C=second[(J-x-j)*W+(J-y-k)];
      double V=-.5*r.gamma*A.T*B.T*C.T*(A.D+B.D+C.D);
      Z factor=(idx==i?2.:4.)*V*A.w*B.w*C.w;
      double alpha=A.th+B.th+C.th;
      Z S=0.;
      for(int l=0;l<4;l++)S+=A.X[l]*B.X[l]*C.X[l];
      Z U=A.q*B.q*C.q,Y=pot*U;
      Z J3=Y+.25*h*h*(grad*(A.l+B.l+C.l)*U+hess*(A.q*B.p*C.p+B.q*A.p*C.p+C.q*A.p*B.p));
      Z defect=Z(0,.25*n2*alpha)*S;
      Z e=polar(1.,-alpha),p1=1.,w=0.;
      for(int l=0;l<16;l++){w+=p1;p1*=e;}
      Z y0=factor*defect*w,y1=factor*(defect+(e-1.)*Y)*w,y2=factor*(defect+(e-1.)*J3)*w;
      Z accum=0.;
      for(int l=0;l<8;l++){
        accum=1.+accum*p1;
        sums[l][0]+=(y0*accum).real();
        sums[l][1]+=(y1*accum).real();
        sums[l][2]+=(y2*accum).real();
      }
   }
 }
 for(int l=0;l<8;l++)printf("%d %d %.17Lg %.17Lg %.17Lg\n",r.i,16*(l+1),sums[l][0],sums[l][1],sums[l][2]);
 fflush(stdout);
}
int main(){Run r;while(r.read())predict(r);}
