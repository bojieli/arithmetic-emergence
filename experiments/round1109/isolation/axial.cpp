#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 int h=atoi(argv[1]),mode=atoi(argv[2]),tag=atoi(argv[3]);
 double v=tag?.2:0,w=70,dt=h/4.,m=sqrt((2-2*cos(2*M_PI/5))/8),A=.009208151015845567*(tag==2?pow(.96,.25):1.);
 int L=mode==0?5600:mode==1?1600:mode==2?3200:2400;
 int U=mode==0?5600:mode==3?4000:3200;
 int R=mode==0?4800:mode==1?1600:2400;
 int nr=R/h+1,nz=(L+U)/h+1,n=nr*nz;
 vector<double>x(n),old(n),d(n),f(n),ax(nz),radial(nr);
 for(int i=0;i<nr;i++){
  radial[i]=-.5*m*m*A*A*exp(-pow(i*h/w,2))*dt*dt;
  for(int j=0;j<nz;j++){
   double s=max(0.,max((i*h-R+800)/800.,(max(-h*j,h*j-(L+U))+800)/800.));
   d[i*nz+j]=mode?.25*dt*s*s*s:0;
   f[i*nz+j]=1/(1+d[i*nz+j]);
  }
 }
 auto wt=[](int i,int j){return i<0?-i:j;};
 auto interp=[](double u,int k){
  double b=1.;for(int i=-1;i<=2;i++)if(i!=k)b*=(u-i)/(k-i);return b;
 };
 for(int t=0;t<=8000;t+=int(dt)){
  double zz=(L+v*t)/h,rr=10./h;
  double probe=0;
  for(int j=-1;j<=2;j++)for(int i=-1;i<=2;i++)probe+=interp(zz-floor(zz),j)*interp(rr-floor(rr),i)*x[(int(rr)+i)*nz+int(zz)+j];
  printf("%d %.15g\n",t,probe);
  for(int j=0;j<nz;j++)ax[j]=exp(-pow((h*j-L-v*t)/(w*sqrt(1-v*v)),2));
  double a=1./192;
  if(!t){
   for(int i=0;i<nr;i++)for(int j=0;j<nz;j++)old[i*nz+j]=.5*radial[i]*ax[j];
  }else for(int i=0;i<nr-2;i++){
   double *q=x.data()+i*nz,*b=old.data()+i*nz;
   auto line=[&](int k){return x.data()+k*nz;};
   double ri=i?1./i:0;
   for(int j=2;j<nz-2;j++){
    double z=16*(q[j-1]+q[j+1])-30*q[j]-q[j-2]-q[j+2];
    double r=i==0?2*(32*q[j+nz]-30*q[j]-2*q[j+2*nz]):16*(q[j-nz]+q[j+nz])-30*q[j]-q[j+2*nz]-line(abs(i-2))[j]+(8*(q[j+nz]-q[j-nz])-q[j+2*nz]+line(abs(i-2))[j])*ri;
    b[j]=(2*q[j]-(1-d[i*nz+j])*b[j]+a*(z+r)+radial[i]*ax[j])*f[i*nz+j];
   }
  }
  x.swap(old);
 }
}
