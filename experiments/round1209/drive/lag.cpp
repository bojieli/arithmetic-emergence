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
 const int n=lround(768/h),N=n*5,steps=lround((T+88)/dt);
 FILE *ref=argc>9?fopen(argv[9],"r"):nullptr;
 vector<double> lagV(1000),lagC(1000);
 double where=0;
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
   u[a0]=a*cc[j];p[a0]=m*a*ss[j];
  }
 }
 auto eval=[&](double t,bool rec,bool init){
  double s=(t>0&&t<T)?pow(sin(M_PI*t/T),2):0.;
  double ds=(t>0&&t<T)?M_PI/T*sin(2*M_PI*t/T):0.;
  double localP=0,dW=0,dP=0,E=0,ME=0,MQ=0,Z=0,P=0;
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
     double pm=-.5*p[a]*(u[i<n-1?a+1:a+1-n]-u[i?a-1:a+n-1])/h;
     P+=pm;
     if(!ref)localP+=pm*(.5+.5*cos(M_PI*clamp((abs(x[i]-where)-12)/6,0.,1.)));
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
   double xe=ME/E,xq=MQ/Z;
   printf("%.12g %.16g %.16g %.16g %.16g %.16g",t,E*h/5,work*h/5,P*h/5,imp*h/5,dW*h/5);
   if(ref){
     if(fscanf(ref,"%lf",&where)!=1)abort();
   }else{
     double e=0,d=0;
     for(int i=0;i<n;i++){
       double w=.5+.5*cos(M_PI*clamp((abs(x[i]-where)-12)/6,0.,1.));
       d+=w*dens[i]*x[i];e+=w*dens[i];
     }
     int r=lround(4*t);lagV[r]=B*localP/e;lagC[r]=d/e;
     printf(" %.16g %.16g",lagV[r],lagC[r]);
   }
   for(double pos:{where}){
    double e=0,qr=0,qi=0;
    for(int i=0;i<n;i++)if(abs(x[i]-pos)<2*W)e+=dens[i];
    double X=pos/h+n/2;int start=floor(X)-3;
    for(int l=0;l<8;l++){
      double w=1;
      for(int r=0;r<8;r++)if(l!=r)w*=(X-start-r)/(l-r);
      for(int j=0;j<5;j++){
       double v=w*u[start+l+j*n]/5; qr+=v*cc[j];qi-=v*ss[j];
      }
    }
    printf(" %.16g %.16g %.16g %.16g",pos,qr,qi,e/E);
   }
   puts("");
   int r=lround(4*t)-128;
   if(r>=0&&!ref)where+=.25*clamp(lagV[r]+(lagC[r]+32*lagV[r]-where)/16,-.4*sqrt(B),.4*sqrt(B));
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
