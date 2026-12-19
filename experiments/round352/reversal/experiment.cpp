#include <cmath>
#include <random>
#include <complex>
#include <iostream>
#include <iomanip>
#include <vector>
#include <string>
#include <cassert>
using namespace std;
using Z=complex<double>;using V=vector<double>;
constexpr double pi=3.14159265358979323846;
double fifth(double x){return x*x*x*x*x;}
int main(int argc,char**argv){
 string mode=argv[1];double N=atof(argv[2]),R=atof(argv[3]),h=atof(argv[4]),T=atof(argv[5]),ratio=atof(argv[6]);int bc=atoi(argv[7]);double delta=atof(argv[8]);
 double dt=ratio*h;int n=lround(R/h),steps=lround(T/dt),stride=lround(8/dt);
 assert(abs(stride*dt-8)<1e-8&&ratio<=1);
 double g=(mode.find("free")!=string::npos?0.:1.),beta=pow(N,6);
 bool first=mode.find("outer")==string::npos,second=mode.find("inner")==string::npos;
 double r1=78,r2=210,w1=96,w2=156;
 auto rr=[](double r,double w){return r*r+w*w*(1./12.-5./(8*pi*pi));};
 double s1=rr(r1,w1),s2=rr(r2,w2);
 double a=1./3200,b=a;
 if(mode.find("lag")!=string::npos){b=1./4800;a=sqrt(((s1+s2)*a*a-s2*b*b)/s1);}
 if(mode.find("rev")!=string::npos)b=-b;
 if(mode.find("still")!=string::npos)b=a=0;
 if(mode.find("blast")!=string::npos){a=b=1./800;}
 if(mode.find("fast")!=string::npos){a=b=1./1600;}
 double E0=(first?.5*(4*pi*pi/(3*w1*w1)+.25*a*a*s1):0)+(second?.5*(4*pi*pi/(3*w2*w2)+.25*b*b*s2):0);
 V v(n+1),old(n+1),next(n+1),ir(n+1);vector<Z> u(n+1),inv(n+1),upper(n+1),work(n+1);
 Z off(0,-dt/(2*h*h)),diag=1.-2.*off;
 for(int j=1;j<=n;j++){
  double r=j*h;ir[j]=1/r;
  if(first&&abs(r-r1)<w1/2)u[j]=polar(sqrt(4/(3*w1))*pow(cos(pi*(r-r1)/w1),2),-.25*a*r*r);
  if(second&&abs(r-r2)<w2/2)u[j]=polar(sqrt(4/(3*w2))*pow(cos(pi*(r-r2)/w2),2),delta-.25*b*r*r);
  inv[j]=1./(diag-off*upper[j-1]);upper[j]=off*inv[j];
 }
 auto source=[&](int j){return g*norm(u[j])*ir[j]-beta*v[j]*pow(v[j]*ir[j],4);};
 for(int j=1;j<n;j++)old[j]=.5*dt*dt*source(j);
 auto init=u; int kind=atoi(argv[9]); mt19937 rng(kind-3); double flux=0,prev=0;Z phase=1.;double theta=0;
 cout<<setprecision(16);
 for(int m=0;m<=steps;m++){
  for(int j=1;j<n;j++){
   double z=v[j]*ir[j];
   next[j]=2*v[j]-old[j]+ratio*ratio*(v[j-1]+v[j+1]-2*v[j])+dt*dt*(g*norm(u[j])*ir[j]-beta*v[j]*z*z*z*z);
  }
  next[n]=bc?2*v[n]-old[n]+2*ratio*ratio*(v[n-1]-v[n])-dt*dt*beta*fifth(v[n]*ir[n])*R:v[n-1]+(ratio-1)/(ratio+1)*(next[n-1]-v[n]);
  if(m==steps/2 && kind){
    bool flip=true;
    for(int j=1;j<=n;j++){
      u[j]=conj(u[j]);
      if(int(j*h/8)!=int((j-1)*h/8))flip=(rng()%2);
      if(kind==1 || kind==12 || (kind>=3 && (j*h<=350 || (kind>=4 && flip))))swap(next[j],old[j]);
    }
  }
  if(m==steps/2 && kind==12){
    V A(n+1),B(n+1);
    double a=0,b=0,d=0;
    for(int j=1;j<n;j++){
      double r=j*h;
      if(abs(r-540)<150)A[j]=pow(cos(pi*(r-540)/300),2);
      if(abs(r-840)<150)B[j]=pow(cos(pi*(r-840)/300),2);
      double w=(next[j]-old[j])/(2*dt);
      a+=w*A[j];b+=w*B[j];d+=A[j]*A[j];
    }
    for(int j=1;j<n;j++){
      double step=dt*((-b-a)*A[j]+(a-b)*B[j])/d;
      next[j]+=step;old[j]-=step;
    }
  }
  double vr=(v[n]-v[n-1]+.5*((next[n]-2*v[n]+old[n])/(ratio*ratio)-h*h*source(n)))/h;
  double ff=bc?0:-vr*(next[n]-old[n])/(2*dt);
  if(m)flux+=.5*dt*(prev+ff);
  prev=ff;
  if(m%stride==0){
   double mass=0,k=0,d=0,c=0,f=0,y=0,I=0,O=0,small=0,M100=0,rad=0,guard=0,front=0,K50=0,E50=0;
   double t=m*dt;
   for(int j=1;j<=n;j++){
    double r=h*j,q=norm(u[j])*h,s=j==n?.5:1.,vel=(next[j]-old[j])/(2*dt);
    mass+=q;I+=q*(r<25?1:r==25?.5:0);O+=q*(r<50?1:r==50?.5:0);small+=q*(r<10?1:r==10?.5:0);M100+=q*(r<100?1:r==100?.5:0);
    double ke=norm(u[j]-u[j-1])/h;
    double grad=.5*pow(v[j]-v[j-1],2)/h,kin=.5*s*h*vel*vel,st=s*h*beta*pow(v[j]*ir[j],6)*r*r/6,inter=g*q*v[j]*ir[j];
    k+=ke;d+=grad;c+=kin;f+=st;y+=inter;
    if(r<=50){K50+=ke;E50+=ke+grad+kin+st-inter;}
    rad+=r*r*q;
    if(j<n&&r>=t-340&&r<=t+340&&t>=360){
     double w=vel-(v[j+1]-v[j-1])/(2*h);
     double h0=h*(abs(r-t)==340?.5:1.);
     guard+=.25*h0*pow(max(0.,w-2*beta/sqrt(r)),2);
     front+=.25*h0*pow(max(0.,w),2);
    }
   }
   double energy=k+d+c+f-y;
   assert(isfinite(energy+flux+mass+front));
   Z z=u[1]/h;
   theta+=arg(z*conj(phase));phase=z;
   double err=0,tv=0;
   for(int j=1;j<n;j++){err+=norm(u[j]-conj(init[j]))*h; tv+=abs(norm(u[j])-norm(init[j]))*h/2;}
   cout<<h<<" "<<kind<<" "<<sqrt(err)<<" "<<tv;
   for(int w:{10,20,40}){
     V bins(int(R/w)+1);
     for(int j=1;j<n;j++)bins[int(j*h/w)]+=norm(u[j])*h;
     double H=0;for(double p:bins)if(p>0)H-=p*log(p);
     cout<<" "<<H;
   }
   cout<<" "<<t<<" "<<mass<<" "<<I<<" "<<O<<" "<<M100<<" "<<small<<" "<<sqrt(rad/mass)<<" "<<energy<<" "<<flux<<" "<<front<<" "<<guard<<" "<<k<<" "<<d<<" "<<c<<" "<<f<<" "<<y<<" "<<norm(z)<<" "<<theta<<" "<<v[1]/h<<" "<<E0<<" "<<K50<<" "<<E50;
   Z overlap=0.;double residual=0;
   for(int j=1;j<n;j++)overlap+=u[j]*init[j];
   for(int j=1;j<n;j++)residual+=h*norm(u[j]-polar(1.,arg(overlap))*conj(init[j]));
   cout<<" "<<sqrt(residual)<<"\n";
  }
  if(m==steps)break;
  for(int j=1;j<n;j++){
   double a=.5*g*dt*v[j]*ir[j];
   u[j]*=Z(cos(a),sin(a));
   work[j]=(u[j]-off*work[j-1])*inv[j];
  }
  for(int j=n-1;j>=1;j--){
   work[j]-=upper[j]*work[j+1];
   double a=.5*g*dt*next[j]*ir[j];
   u[j]=(2.*work[j]-u[j])*Z(cos(a),sin(a));
  }
  v.swap(old);v.swap(next);
 }
}
