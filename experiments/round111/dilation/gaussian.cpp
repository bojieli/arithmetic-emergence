#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
const double k=.20890894205034952,pi=acos(-1.),C=12*(1+k);
struct Mode{double x,w,l;};
struct Triple{double v=0,u=0,y=0;
 void add(double f,double a,double b){v+=f;u+=f*a;y+=f*b;}
};
int main(){
 for(int d=2;d<=5;d++) for(int N:{1200,4800,19200})for(double R:{10,20,40,80})for(double mu:{0.,.001})for(int m:{12,24}){
  double w=3./d;
  vector<Mode> modes;
  Triple P,K;
  for(int i=0;i<=N/2;i++){
   double q=2*pi*i/N,x=q*q*R*R;if(x>100)break;
   double u=(i==0?1:2),l=4*w*(k*pow(sin(q/2),2)+pow(sin(5*q/2),2));
   modes.push_back({x,u/N,l});
   P.add(u*exp(-x),-2*x,4*x*x-4*x);
   K.add(u*exp(-x)*l*d,-2*x,4*x*x-4*x);
  }
  K.v/=P.v;K.u=(K.u-K.v*P.u)/P.v;K.y=(K.y-K.v*P.y-2*K.u*P.u)/P.v;
  // (1-l/C)^2/(l+mu) = (1+mu/C)^2/(l+mu) + l/C^2 - 2/C - mu/C^2
  Triple V;
  for(int j=-30*m;j<=20*m;j++){
   double t=exp(double(j)/m);
   if(t*mu>60)continue;
   double a=0,b=0,c=0;
   for(auto r:modes){
    double e=r.w*exp(-.5*r.x-t*r.l);
    a+=e;b-=e*r.x;c+=e*r.x*(r.x-2);
   }
   double factor=t/m*exp(-mu*t)*pow(1+mu/C,2);
   V.v+=factor*(pow(a,d)-pow(1./N,d));
   V.u+=factor*d*pow(a,d-1)*b;
   V.y+=factor*d*pow(a,d-2)*(a*c+(d-1)*b*b);
  }
  Triple A,B;
  for(auto r:modes){double e=r.w*exp(-.5*r.x);A.add(e,-r.x,r.x*(r.x-2));B.add(e*r.l,-r.x,r.x*(r.x-2));}
  double a=A.v,b=A.u,c=A.y,H=-2/C-mu/(C*C),J=d/(C*C);
  V.v+=H*(pow(a,d)-pow(1./N,d))+J*pow(a,d-1)*B.v;
  V.u+=H*d*pow(a,d-1)*b+J*pow(a,d-2)*(a*B.u+(d-1)*b*B.v);
  V.y+=H*d*pow(a,d-2)*(a*c+(d-1)*b*b)+J*pow(a,d-3)*(a*a*B.y+2*(d-1)*a*b*B.u+(d-1)*(a*c+(d-2)*b*b)*B.v);
  printf("%d %d %.0f %g %d %.17g %.17g %.17g %.17g %.17g %.17g\n",d,N,R,mu,m,K.v,K.u,K.y,V.v,V.u,V.y);
 }
}
