#include <cmath>
#include <complex>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Z=complex<double>;
int main(int argc,char** argv){
 double U=atof(argv[1]),A=.009208151015845567/atof(argv[2]),h=atof(argv[3]),dt=atof(argv[4]),W=atof(argv[6]);
 int mode=atoi(argv[5]),n=lround(9600/h)+1,K=lround(1/dt);
 double m2=(2-2*cos(2*M_PI/5))/8,r=(3+sqrt(5.))/2-U*sqrt(5.);
 vector<double> a(5*n),b(5*n),D(n);
 for(int i=1;i<n;i++){
  double x=i*h;D[i]=1/x;
  double amp=x*A*.5*exp(-.5*x*x/(W*W)),theta=atof(argv[7]);
  a[n+i]=amp*cos(theta);a[2*n+i]=amp*sin(theta);
  a[3*n+i]=amp*atof(argv[8]);
  b[4*n+i]=-atof(argv[9])*sqrt(m2*r)*a[3*n+i];
  b[n+i]=sqrt(m2)*a[2*n+i];b[2*n+i]=-sqrt(m2)*a[n+i];
 }
 double m=sqrt(m2),n2=sqrt(m2*r),om=2*asin(dt*m/2),on=2*asin(dt*n2/2);
 double M=cos(om/2),N=cos(on/2),gain[2][3];
 for(int i=0;i<2;i++)for(int j=0;j<3;j++){
  double a=(1-2*i)*om+(2-2*j)*on;
  if(abs(sin(a/2))<1e-8)exit(4);
  gain[i][j]=dt*5*m2*(r+.5)*(j==1?2:1)/(2*sin(a/2));
 }
 for(int t=0;t<=8000*K;t++){
  double J=0,I=0,T=0,secondary=0,corr=0;
  auto step=[&](int i){
   double B=1+a[i]*D[i];
   Z q=Z(a[n+i],a[2*n+i])*D[i],z=Z(a[3*n+i],a[4*n+i])*D[i];
   Z Q=conj(q),S=conj(z),q2=q*q;
   double d=1+r*.5;
   double f=2*B*(norm(q)+r*norm(z))+2*d*real(q2*S);
   Z g=B*B*q+2*d*B*Q*z+.5*r*norm(q)*q;
   Z j=r*B*B*z+d*B*q2;
   if(mode==1){
    Z L=2.*B*q+2.*Q*z+S*S,M=r*(2.*B*z+q2+2.*Q*S);
    f=real(Q*L+S*M);
    g=.5*(B*L+Q*M+z*conj(L)+S*conj(M));
    j=.5*(B*M+q*L+Q*conj(M)+S*conj(L));
   }
   if(mode==2){
    double e=r+.5;
    f+=2*e*real(z*z*q);
    g+=e*B*S*S;
    j+=2*e*B*Q*S;
   }
   double R=i*h;
   T+=dt*dt*m2*R*R*imag(Q*g+2.*S*j);
   double forces[5]={f,g.real(),g.imag(),j.real(),j.imag()};
   for(int k=0;k<5;k++){
    int l=k*n+i;
    double lap=(16*(a[l-1]+a[l+1])-30*a[l]-a[l+2]-(i==1?-a[l]:a[l-2]))/(12*h*h);
    double ac=lap-m2*forces[k]*i*h;
    b[l]=t?2*a[l]-b[l]+dt*dt*ac:a[l]+dt*(b[l]+.5*dt*ac);
   }
   double Jq=a[2*n+i]*b[n+i]-a[n+i]*b[2*n+i];
   double Jz=2*(a[4*n+i]*b[3*n+i]-a[3*n+i]*b[4*n+i]);
   J+=Jq/dt;secondary+=Jz/dt;
   Z q1(b[n+i],b[2*n+i]),z1(b[3*n+i],b[4*n+i]);
   Z q0(a[n+i],a[2*n+i]),z0(a[3*n+i],a[4*n+i]);
   Z qv=Z(0,1)*(q1-q0)/(dt*m),zv=Z(0,1)*(z1-z0)/(dt*n2);
   Z qm=(q1+q0)/(2*M),zm=(z1+z0)/(2*N);
   Z qa[2]={.5*(qm+qv),.5*(qm-qv)},za[2]={.5*(zm+zv),.5*(zm-zv)};
   for(int k=0;k<2;k++)
    corr+=D[i]*real(qa[k]*(gain[k][0]*za[0]*za[0]+gain[k][1]*za[0]*za[1]+gain[k][2]*za[1]*za[1]));
  };
  step(1);for(int i=2;i<n-2;i++)step(i);
  double v[]={J,secondary,corr};fwrite(v,8,3,stdout);
  a.swap(b);
 }
}
