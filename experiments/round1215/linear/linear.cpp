#include <cmath>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <cstdlib>
using namespace std;
const double B=.95;
int main(int argc,char**argv){
 double h=atof(argv[1]),W=atof(argv[2]);int kind=atoi(argv[3]),div=atoi(argv[4]);
 int n=lround(1280/h);double dt=h/div,ih=1/h;
 vector<double> x(n),g(n),a(n),rho(n),q(4*n),p(4*n),d(4*n);
 double m[2],mass[2];
 for(int k=0;k<2;k++){mass[k]=(1-cos(2*M_PI*(k+1)/5))/4;m[k]=sqrt(mass[k]);}
 for(int i=0;i<n;i++){
  double X=(i-n/2)*h;x[i]=X;
  double f=exp(-.5*X*X/(W*W)),r=clamp((abs(X)-240.)/48,0.,1.);
  g[i]=kind==0?0:X*exp(-.5*X*X/(96*96))*(1-r*r*r*(10-15*r+6*r*r))/128;
  for(int k=0;k<2;k++){q[2*k*n+i]=f;p[(2*k+1)*n+i]=-m[k]*f;}
 }
 double work=0;
 auto eval=[&](double t,bool record){
  double s=(t>0&&t<128)?pow(sin(M_PI*t/128),2):0;
  double ds=(t>0&&t<128)?M_PI/128*sin(2*M_PI*t/128):0;
  double rate=0;
  if(record)fill(rho.begin(),rho.end(),0.);
  if(t<=128){
   for(int i=0;i<n;i++)a[i]=kind==2?pow(1-.5*g[i]*s,2):1-g[i]*s;
  }
  double mom[2]={},ene[2]={},me[2]={};
  for(int k=0;k<4;k++){
   auto Q=q.data()+k*n,U=p.data()+k*n,H=d.data()+k*n;double mm=mass[k/2];
   double M=0,E=0,ME=0;
   H[0]=B*(Q[1]+Q[n-1]-2*Q[0])*ih*ih-mm*a[0]*Q[0];
   H[n-1]=B*(Q[n-2]+Q[0]-2*Q[n-1])*ih*ih-mm*a[n-1]*Q[n-1];
   for(int i=1;i<n-1;i++)H[i]=B*(Q[i-1]+Q[i+1]-2*Q[i])*ih*ih-mm*a[i]*Q[i];
   if(ds)for(int i=0;i<n;i++)rate-=.5*mm*ds*g[i]*(kind==2?1-.5*g[i]*s:1)*Q[i]*Q[i];
   if(record){
    for(int i=0;i<n;i++){
     double l=(Q[i]-Q[i?i-1:n-1])*ih,r=(Q[i+1<n?i+1:0]-Q[i])*ih;
     double e=.5*(U[i]*U[i]+mm*a[i]*Q[i]*Q[i]+.5*B*(l*l+r*r));
     M-=.5*U[i]*(r+l);E+=e;ME+=e*x[i];rho[i]+=e;
    }
    mom[k/2]+=M;ene[k/2]+=E;me[k/2]+=ME;
   }
  }
  if(record){
   double E=ene[0]+ene[1],X=(me[0]+me[1])/E;
   double out[16]={t,X,h*E,h*work,B*(mom[0]+mom[1])/E,me[0]/ene[0],me[1]/ene[1],ene[0]/E,B*mom[0]/ene[0],B*mom[1]/ene[1]};
   for(int i=0;i<n;i++){
    if(abs(x[i]-X)<24)out[10]+=rho[i]/E;
    if(abs(x[i]-X)<2*W)out[11]+=rho[i]/E;
   }
   int j=int(X/h+n/2)-3;double f=X/h+n/2-j;
   for(int i=0;i<8;i++){
    double w=1;for(int b=0;b<8;b++)if(i!=b)w*=(f-b)/(i-b);
    for(int k=0;k<4;k++)out[12+k]+=w*q[k*n+j+i];
   }
   fwrite(out,8,16,stdout);
   if(t==128){fwrite(q.data(),8,4*n,stdout);fwrite(p.data(),8,4*n,stdout);}
  }
  return rate;
 };
 double c=1/(2-cbrt(2.)),w=eval(0,true);
 for(int step=1;step<=lround(368/dt);step++){
  double t=(step-1)*dt;
  for(int r=0;r<3;r++){
   double H=dt*(r==1?1-2*c:c);
   for(int i=0;i<4*n;i++){p[i]+=.5*H*d[i];q[i]+=H*p[i];}
   t+=H;if(r==2)t=step*dt;
   double dw=eval(t,false);work+=.5*H*(w+dw);w=dw;
   for(int i=0;i<4*n;i++)p[i]+=.5*H*d[i];
  }
  if(step%lround(.25/dt)==0)eval(step*dt,true);
 }
}
