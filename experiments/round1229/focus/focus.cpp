#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <array>
using namespace std;
#include "graph.h"
using Cell=array<double,25>;
const double B=.95,Q=1/sqrt(8.),A=.009208151015845567;
int main(int argc,char**argv){
 int k=atoi(argv[1]),W=atoi(argv[2]),type=atoi(argv[3]);
 double h=atof(argv[4]),dt=h/atoi(argv[5]),lam=atof(argv[6])/128,T=atof(argv[7]),L=atof(argv[8]);
 const int n=lround(1280/h),N=n*25,steps=lround((atof(argv[11])==1?352.:256.)/dt);
 double Om=.8/h,work=0,imp=0;
 vector<double> u(N),p(N),z(2*N),b(2*N),acc(N),y(2*N),f(N),dens(n),x(n),weight(n),grad(n),power(n);
 const double *cr[2]={r0,k==1?r1:r2}, *si[2]={i0,k==1?i1:i2};
 const double m=k==1?m1:m2;
 for(int i=0;i<n;i++){
  x[i]=(i-n/2)*h;double X=x[i],a=A*exp(-.5*X*X/(W*W));
  double r=clamp((abs(X)-240.)/48,0.,1.);
  double F=1-r*r*r*(10-15*r+6*r*r),dF=-30*r*r*(1-r)*(1-r)*copysign(1.,X)/48;
  weight[i]=lam*X*exp(-.5*X*X/(L*L))*F;
  grad[i]=lam*exp(-.5*X*X/(L*L))*((1-X*X/(L*L))*F+X*dF);
  for(int j=0;j<25;j++){
   int a0=i*25+j;
   double F=a*atof(argv[9]),sign=atof(argv[10]);
   double r=atof(argv[11]);
   auto S=[](double v){v=clamp(v,0.,1.);return v*v*v*(10-15*v+6*v*v);};
   auto G=[](double v){v=clamp(v,0.,1.);return 30*v*v*(1-v)*(1-v);};
   double l=(-X-96)/32;
   bool sine=atoi(argv[12]);double r0=clamp(l,0.,2.);
   double Z=sine?pow(sin(M_PI*r0/2),2):S(l)-S(l-1);
   double V=sine?M_PI/2*sin(M_PI*r0):G(l)-G(l-1);
   double cutoff=1-S((fabs(X)-72)/24);
   u[a0]=(r-1)*Z;p[a0]=sqrt(B)*(r-1)*V/32;
   for(int mode=0;mode<2;mode++){
    double mass=mode?m:m0,width=sqrt(B*256/mass);
    double phi=-atof(argv[14])*.5*X*X/(width*width);
    double fac=cutoff*A*atof(argv[9])*sqrt(12/width)*exp(-.5*X*X/(width*width));
    double c=cr[mode][j],s0=si[mode][j];
    u[a0]+=fac*(cos(phi)*c-sin(phi)*s0);
    p[a0]+=mass*fac*(sin(phi)*c+cos(phi)*s0);
   }
  }
 }
 double xe=0;double ratio=atof(argv[11]);auto rho=[&](double t,double pos){
   double v=clamp((sqrt(B)*t-pos-96)/32,0.,2.);
   if(atoi(argv[12]))return 1+(ratio-1)*pow(sin(M_PI*v/2),2);
   v=min(v,2-v);
   return 1+(ratio-1)*v*v*v*(10-15*v+6*v*v);
 };
 auto vel=[&](double t,double pos){double r=rho(t,pos);return sqrt(B)*(r*r-1)/(r*r+1);};
 int ys[25],yr[25];
 for(int j=0;j<25;j++){
  ys[j]=atoi(argv[13])?j/5*5+(j+1)%5:ny[j];
  yr[j]=atoi(argv[13])?j/5*5+(j+4)%5:py[j];
 }
 auto eval=[&](double t,bool rec,bool init){
  double s=(t>0&&t<T)?pow(sin(M_PI*t/T),2):0.;
  double ds=(t>0&&t<T)?M_PI/T*sin(2*M_PI*t/T):0.;
  double dW=0,dP=0,E=0,ME=0,MQ=0,Z=0,P=0;
  if(rec)fill(dens.begin(),dens.end(),0.);
  for(int i=0;i<n;i++){
   Cell g,du;
   int base=i*25,right=(i==n-1?0:base+25),left=i?base-25:N-25;
   for(int j=0;j<25;j++){
    int a=base+j;
    g[j]=(u[right+j]-u[a])/h;du[j]=u[a]*(2+u[a]);
   }
   for(int j=0;j<25;j++){
    int a=base+j;
    double F=.5*Q*(g[nx[j]]*g[nx[j]]-g[j]*g[j]);
    double G=.5*Q*(g[ys[j]]*g[ys[j]]-g[j]*g[j]);
    if(init){z[a]=-F;z[a+N]=-G;}
    y[a]=z[a]+F;y[a+N]=z[a+N]+G;
   }
   double H=1-(type==2?.5:1.)*weight[i]*s;
   double coeff=type==2?H*H:H,scale=type==2?H:1.;
   double U=0;
   for(int j=0;j<25;j++){
    int a=base+j;
    f[a]=g[j]*(B+Q*(y[base+px[j]]-y[a]+y[N+base+yr[j]]-y[N+a]));
    acc[a]=coeff*(1+u[a])*(du[nx[j]]+du[px[j]]+du[ys[j]]+du[yr[j]]-4*du[j])/16;
    double l=du[j]-du[nx[j]],r=du[j]-du[ys[j]];
    U+=(l*l+r*r)/64;
    if(rec){
     double e=.5*(B*g[j]*g[j]+y[a]*y[a]+b[a]*b[a]+y[N+a]*y[N+a]+b[N+a]*b[N+a]);
     dens[i]+=.5*(e+p[a]*p[a]);dens[(i+1)%n]+=.5*e;
     P-=.5*p[a]*(u[right+j]-u[left+j])/h;
    }
   }
   if(rec)dens[i]+=U*coeff;
   dW-=weight[i]*ds*scale*U;dP+=grad[i]*s*scale*U;
  }
  for(int a=0;a<N;a++)acc[a]+=(f[a]-f[a<25?a+N-25:a-25])/h;
  if(rec){
   for(int i=0;i<n;i++){E+=dens[i];ME+=x[i]*dens[i];}
   double xm=0,den=0,loc=0;
   for(int i=0;i<n;i++){
    int ip=(i+1)%n;double mp=0,mg=0;
    for(int j=0;j<25;j++){mp+=p[25*i+j]/25;mg+=(u[25*ip+j]-u[25*i+j])/(25*h);}
    double e=dens[i]-12.5*mp*mp-6.25*B*mg*mg;
    double gl=0;for(int j=0;j<25;j++)gl+=(u[25*i+j]-u[25*((i+n-1)%n)+j])/(25*h);
    e-=6.25*B*gl*gl;xm+=x[i]*e;den+=e;if(abs(x[i]-xe)<24)loc+=e;
   }

   printf("%.12g %.16g %.16g %.16g %.16g %.16g",t,E*h/25,work*h/25,P*h/25,imp*h/25,dW*h/25);
   Cell local{}; double seen=0;
   for(int mode:{0,1}){double pos=xe;
    double e=0,qr=0,qi=0;
    for(int i=0;i<n;i++)if(abs(x[i]-pos)<2*W)e+=dens[i];
    double X=pos/h+n/2;int start=floor(X)-3;
    for(int l=0;l<8;l++){
      double w=1;
      for(int r=0;r<8;r++)if(l!=r)w*=(X-start-r)/(l-r);
      for(int j=0;j<25;j++){
       double v=w*u[(start+l)*25+j]/25; qr+=v*cr[mode][j];qi-=v*si[mode][j];
       if(!mode)local[j]+=v*25;
      }
    }
    seen+=2*(qr*qr+qi*qi);
    printf(" %.16g %.16g %.16g %.16g",pos,qr,qi,e/E);
   }
   double avg=0,total=0;
   for(double c:local){avg+=c/25;total+=c*c/25;}
   printf(" %.16g %.16g %.16g %.16g %.16g %.16g %.16g\n",1+avg,rho(t,xe),xm/den,loc/den,den*h/25,vel(t,xe),1-seen/(total-avg*avg));
  }
  return pair<double,double>(dW,dP);
 };
 double C1=1/(2-cbrt(2.)),C2=1-2*C1;
 auto kick=[&](double a){
  for(int i=0;i<N;i++){p[i]+=a*acc[i];b[i]-=a*Om*y[i];b[N+i]-=a*Om*y[N+i];}
 };
 auto drift=[&](double a){for(int i=0;i<N;i++){u[i]+=a*p[i];z[i]+=Om*a*b[i];z[N+i]+=Om*a*b[N+i];}};
 auto rates=eval(0,true,true);int stride=lround(.25/dt);
 for(int step=1;step<=steps;step++){
  double time=(step-1)*dt;
  double k1=vel(time,xe),k2=vel(time+dt/2,xe+dt*k1/2),k3=vel(time+dt/2,xe+dt*k2/2),k4=vel(time+dt,xe+dt*k3);
  xe+=dt*(k1+2*k2+2*k3+k4)/6;
  for(int r=0;r<3;r++){
   double a=(r==1?C2:C1)*dt;
   kick(.5*a);drift(a);time+=a;
   bool rec=r==2&&step%stride==0;
   if(r==2)time=step*dt;
   auto next=eval(time,false,false);
   work+=.5*a*(rates.first+next.first);imp+=.5*a*(rates.second+next.second);
   kick(.5*a);rates=next;
   if(rec)rates=eval(time,true,false);
  }
 }
}
