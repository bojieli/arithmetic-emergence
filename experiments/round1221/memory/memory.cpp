#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <array>
using namespace std;
using Cell=array<double,5>;
const double B=.95,Q=1/sqrt(8.),A=.009208151015845567;
int main(int argc,char**argv){
 int k=atoi(argv[1]),W=atoi(argv[2]),type=atoi(argv[3]);
 double h=atof(argv[4]),dt=h/atoi(argv[5]),lam=atof(argv[6])/128,T=atof(argv[7]),L=atof(argv[8]);
 const int n=lround(1280/h),N=n*5,steps=lround(((atof(argv[11])==1?352.:256.))/dt);
 double Om=.8/h,m=sqrt((1-cos(2*M_PI*k/5))/4),work=0,imp=0;
 vector<double> u(N),p(N),z(N),b(N),acc(N),y(N),f(N),dens(n),x(n),weight(n),grad(n),power(n);
 Cell cc,ss;
 for(int j=0;j<5;j++){cc[j]=cos(2*M_PI*k*j/5);ss[j]=sin(2*M_PI*k*j/5);}
 for(int i=0;i<n;i++){
  x[i]=(i-n/2)*h;double X=x[i],a=A*exp(-.5*X*X/(W*W));
  double r=clamp((abs(X)-240.)/48,0.,1.);
  double F=1-r*r*r*(10-15*r+6*r*r),dF=-30*r*r*(1-r)*(1-r)*copysign(1.,X)/48;
  weight[i]=lam*X*exp(-.5*X*X/(L*L))*F;
  grad[i]=lam*exp(-.5*X*X/(L*L))*((1-X*X/(L*L))*F+X*dF);
  for(int j=0;j<5;j++){
   int a0=i+j*n;
   double F=a*atof(argv[9]),sign=atof(argv[10]);
   double r=atof(argv[11]);
   auto S=[](double v){v=clamp(v,0.,1.);return v*v*v*(10-15*v+6*v*v);};
   auto G=[](double v){v=clamp(v,0.,1.);return 30*v*v*(1-v)*(1-v);};
   double l=(-X-96)/32;
   bool sine=atoi(argv[12]);double r0=clamp(l,0.,2.);
   double Z=sine?pow(sin(M_PI*r0/2),2):S(l)-S(l-1);
   double V=sine?M_PI/2*sin(M_PI*r0):G(l)-G(l-1);
   u[a0]=(r-1)*Z+F*(cos(2*M_PI*j/5)+sign*cos(4*M_PI*j/5));
   p[a0]=sqrt(B)*(r-1)*V/32+F*(sqrt((1-cos(2*M_PI/5))/4)*sin(2*M_PI*j/5)+sign*sqrt((1-cos(4*M_PI/5))/4)*sin(4*M_PI*j/5));
  }
 }
 double xe=0;double ratio=atof(argv[11]);auto rho=[&](double t,double pos){
   double v=clamp((sqrt(B)*t-pos-96)/32,0.,2.);
   if(atoi(argv[12]))return 1+(ratio-1)*pow(sin(M_PI*v/2),2);
   v=min(v,2-v);
   return 1+(ratio-1)*v*v*v*(10-15*v+6*v*v);
 };
 auto vel=[&](double t,double pos){double r=rho(t,pos);return sqrt(B)*(r*r-1)/(r*r+1);};
 auto eval=[&](double t,bool rec,bool init){
  double s=(t>0&&t<T)?pow(sin(M_PI*t/T),2):0.;
  double ds=(t>0&&t<T)?M_PI/T*sin(2*M_PI*t/T):0.;
  double dW=0,dP=0,E=0,ME=0,MQ=0,Z=0,P=0;
  if(rec)fill(dens.begin(),dens.end(),0.);
  for(int i=0;i<n;i++){
   Cell g,du;
   for(int j=0;j<5;j++){
    int a=i+j*n;
    g[j]=(u[i<n-1?a+1:a+1-n]-u[a])/h;du[j]=u[a]*(2+u[a]);
   }
   for(int j=0;j<5;j++){
    int a=i+j*n,l=(j+1)%5;
    double F=.5*Q*(g[l]*g[l]-g[j]*g[j]);
    if(init)z[a]=-F;
    y[a]=z[a]+F;
   }
   double H=1-(type==2?.5:1.)*weight[i]*s;
   double coeff=type==2?H*H:H,scale=type==2?H:1.;
   double U=0,qr=0,qi=0;
   for(int j=0;j<5;j++){
    int a=i+j*n,l=(j+1)%5,r=(j+4)%5;
    f[a]=g[j]*(B+Q*(y[i+r*n]-y[a]));
    acc[a]=coeff*(1+u[a])*(du[l]+du[r]-2*du[j])/16;
    U+=(du[j]-du[l])*(du[j]-du[l])/64;
    if(rec){
     qr+=u[a]*cc[j];qi-=u[a]*ss[j];
     double e=.5*(B*g[j]*g[j]+y[a]*y[a]+b[a]*b[a]);
     dens[i]+=.5*(e+p[a]*p[a]);dens[(i+1)%n]+=.5*e;
     P-=.5*p[a]*(u[i<n-1?a+1:a+1-n]-u[i?a-1:a+n-1])/h;
    }
   }
   if(rec){
    double q=qr*qr+qi*qi;power[i]=q;MQ+=q*x[i];Z+=q;
    dens[i]+=U*coeff;
   }
   dW-=weight[i]*ds*scale*U;dP+=grad[i]*s*scale*U;
  }
  for(int j=0;j<5;j++)for(int i=0;i<n;i++){
    int a=i+j*n;acc[a]+=(f[a]-f[i?a-1:a+n-1])/h;
  }
  if(rec){
   for(int i=0;i<n;i++){E+=dens[i];ME+=x[i]*dens[i];}
   double xm=0,den=0,loc=0;
   for(int i=0;i<n;i++){
    int ip=(i+1)%n;double mp=0,mg=0;
    for(int j=0;j<5;j++){mp+=p[i+j*n]/5;mg+=(u[ip+j*n]-u[i+j*n])/(5*h);}
    double e=dens[i]-2.5*mp*mp-1.25*B*mg*mg;
    double gl=0;for(int j=0;j<5;j++)gl+=(u[i+j*n]-u[(i+n-1)%n+j*n])/(5*h);
    e-=1.25*B*gl*gl;xm+=x[i]*e;den+=e;if(abs(x[i]-xe)<24)loc+=e;
   }
   double xq=MQ/Z;
   printf("%.12g %.16g %.16g %.16g %.16g %.16g",t,E*h/5,work*h/5,P*h/5,imp*h/5,dW*h/5);
   double mean=0;for(int mode:{1,2}){double pos=xe;
    double e=0,qr=0,qi=0;
    for(int i=0;i<n;i++)if(abs(x[i]-pos)<2*W)e+=dens[i];
    double X=pos/h+n/2;int start=floor(X)-3;
    for(int l=0;l<8;l++){
      double w=1;
      for(int r=0;r<8;r++)if(l!=r)w*=(X-start-r)/(l-r);
      for(int j=0;j<5;j++){
       double v=w*u[start+l+j*n]/5; if(mode==1)mean+=v;qr+=v*cos(2*M_PI*mode*j/5);qi-=v*sin(2*M_PI*mode*j/5);
      }
    }
    printf(" %.16g %.16g %.16g %.16g",pos,qr,qi,e/E);
   }
   printf(" %.16g %.16g %.16g %.16g %.16g %.16g\n",1+mean,rho(t,xe),xm/den,loc/den,den*h/5,vel(t,xe));
  }
  return pair<double,double>(dW,dP);
 };
 double C1=1/(2-cbrt(2.)),C2=1-2*C1;
 auto kick=[&](double a){
  for(int i=0;i<N;i++){p[i]+=a*acc[i];b[i]-=a*Om*y[i];}
 };
 auto drift=[&](double a){for(int i=0;i<N;i++){u[i]+=a*p[i];z[i]+=Om*a*b[i];}};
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
