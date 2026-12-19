#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
const double pi=acos(-1.),D=1.0000092692679043;
double density(double w,double a,double b,bool diff){
 double s=w*w-1;
 if(!diff){
  double p2=(s-(a+b)*(a+b))*(s-(a-b)*(a-b))/(4*s);
  return s<=0||p2<=0?0:pow(p2,2.5)/(15*pi*pi*sqrt(s));
 }
 // Integrate transverse power over E1. z=wE1+(w²−1+a²−b²)/2
 double d=(s+a*a-b*b)/2,A=1-w*w,B=-2*w*d,C=-a*a-d*d;
 if(A<=0)return 0;
 double lo=max(a,(-2*C)/(B+sqrt(B*B-4*A*C))),hi=hypot(2.,a);
 if(lo>=hi)return 0;
 auto primitive=[&](double x){return x*(C*C+x*(B*C+x*((B*B+2*A*C)/3+x*(A*B/2+x*A*A/5))));};
 return (primitive(hi)-primitive(lo))/(16*pi*pi);
}
void run(int n,double a,double b,int channel){
 bool diff=channel>=3;
 double edge=diff?1:sqrt(1+(a+b)*(a+b)),width=1./n;
 double w0=diff?edge-width:edge,w1=diff?edge:edge+width;
 long double plus=0,cross=0,maxterm=0;
 int col=0;long long count=0;
 for(int iz=-2*n;iz<=2*n;iz++){
  double z=double(iz)/n,limit=width;
  if(diff){
   double e=(2*z+1+b*b-a*a-w0*w0)/(2*w0);
   if(e<=0)continue;
   limit=min(4-z*z,e*e-z*z-a*a);
  }
  if(limit< -1e-12)continue;
  int imax=int(sqrt(max(limit,0.))*n+1e-7);
  for(int ix=0;ix<=imax;ix++)for(int iy=0;iy<=ix;iy++){
   double x=double(ix)/n,y=double(iy)/n,t=x*x+y*y;
   if(t>limit+1e-13)continue;
   double e=sqrt(t+z*z+a*a),f=sqrt(t+(diff?z+1:z-1)*(diff?z+1:z-1)+b*b);
   if(e*f==0)continue;
   double w=f+(diff?-e:e);
   if(w<w0-1e-13||w>w1+1e-13)continue;
   int m=(ix?2:1)*(iy?2:1)*(ix==iy?1:2);
   if(ix==0&&abs(w-1)<1e-12)col++;
   double q=1/(4*e*f*pow(2*pi*n,3));
   plus+=m*q*(x*x-y*y)*(x*x-y*y);
   cross+=m*q*4*x*x*y*y;
   maxterm=max(maxterm,(long double)(q*t*t));count+=m;
  }
 }
 double ref=0;
 for(int i=0;i<8192;i++)ref+=density(w0+width*(i+.5)/8192,a,b,diff)*width/8192;
 printf("%d %d %.12g %.12g %lld %d %.12Lg %.12Lg %.12Lg %.12g %.10Lg %.12Lg %.12Lg\n",n,channel,edge,width,count,col,plus,cross,plus+cross,ref,(plus+cross)/ref,maxterm,plus+cross+1);
}
int main(){
 puts("n channel edge width count collinear_exact plus cross total reference ratio max_single with_unit_atom");
 double a=sqrt(.21591825714206947*D),b=sqrt(.2887050573598009*D);
 for(int n:{8,16,32,64,128,256}){
  run(n,0,0,0);run(n,a,a,1);run(n,b,b,2);run(n,0,0,3);run(n,a,hypot(a,b),4);
 }
}
