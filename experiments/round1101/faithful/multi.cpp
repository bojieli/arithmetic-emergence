#include <algorithm>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
using namespace std;
using V=vector<double>;
template<int NX,bool FREE>void run(int T,double h,double dt,int L,double W,int bit,int mode){
 constexpr int N=5*NX;
 double m=sqrt((2-2*cos(2*M_PI/5))/8),A=.009208151015845567;
 double m1=sqrt(m*m+(2-2*cos(2*M_PI/25))/8),B=mode==3?m/m1:1;
 int n=round(L/h),size=n*N;
 V a(size),b(size),u(size),left(n),right(n),den(n),hold(n),acc(size),volume(n),v(size);
 double init[4][125];
 if(fread(init,8,500,stdin)!=500)exit(2);
 int edges[N][4];
 for(int k=0;k<N;k++){
  int x=k/5,z=k%5;
  edges[k][0]=5*((x+1)%NX)+z;edges[k][1]=5*((x+NX-1)%NX)+z;
  edges[k][2]=5*x+(z+1)%5;edges[k][3]=5*x+(z+4)%5;
 }
 for(int i=0;i<n;i++){
  double r=(i+.5)*h,g=pow(fmax(0.,2*r/L-1),3)*.25*dt;
  volume[i]=pow(h,3)*(i*(i+1)+1./3);
  left[i]=pow(i*h,2)/volume[i]/h;
  right[i]=(i==n-1?0:pow((i+1)*h,2)/volume[i]/h);
  den[i]=1/(1+g);hold[i]=1-g;
  for(int k=0;k<N;k++){
   double s=B*A*exp(-.5*r*r/(W*W));
   a[k*n+i]=s*(init[0][k]+init[2][k]);
   b[k*n+i]=m*s*(bit*init[1][k]+init[3][k]);
  }
 }
 int stride=round(100/dt);
 for(int t=0;t<=lround(T/dt);t++){
  bool read=t%stride==0;
  for(int i=0;i<size;i++)u[i]=a[i]*(FREE?1:2*B+a[i]);
  for(int k=0;k<N;k++){
   auto p=a.data()+k*n,q=b.data()+k*n;
   auto z=u.data()+k*n, x=u.data()+edges[k][0]*n,y=u.data()+edges[k][1]*n,w=u.data()+edges[k][2]*n,s=u.data()+edges[k][3]*n;
   auto update=[&](int i){
    double f=.125*(NX==1?2*z[i]-w[i]-s[i]:4*z[i]-x[i]-y[i]-w[i]-s[i]);
    double lap=left[i]*(p[max(0,i-1)]-p[i])+right[i]*(p[min(n-1,i+1)]-p[i]);
    double ac=lap-(FREE?f:.5*(B+p[i])*f);
    double next=!t?p[i]+dt*(q[i]*hold[i]+.5*dt*ac):den[i]*(2*p[i]-hold[i]*q[i]+dt*dt*ac);
    if(read){v[i+k*n]=t?(next-q[i])/(2*dt):q[i];acc[i+k*n]=f;}
    q[i]=next;
   };
   update(0);update(n-1);
   for(int i=1;i<n-1;i++)update(i);
  }
  if(read){
   double J=0,Q=0,E=0,I=0,S=0; double rr[2]={},ii[2]={},dr[2]={},di[2]={};
   for(int x=0;x<NX;x++){
    double qr=0,qi=0,pr=0,pi=0;
    for(int y=0;y<5;y++){
     int j=(5*x+y)*n+round(10/h);
     double c=cos(2*M_PI*y/5),s=-sin(2*M_PI*y/5);
     double g=.1*(a[j]+a[j-1]),b=.1*(v[j]+v[j-1])/m;
     qr+=g*c;qi+=g*s;pr+=b*c;pi+=b*s;S+=g/NX;
    }
    for(int k=0;k<2;k++){
     double C=cos(2*M_PI*k*x/25)/NX,D=-sin(2*M_PI*k*x/25)/NX;
     rr[k]+=qr*C-qi*D;ii[k]+=qr*D+qi*C;dr[k]+=pr*C-pi*D;di[k]+=pr*D+pi*C;
    }
    J+=4*(qi*pr-qr*pi)/NX; Q+=2*(qr*qr+qi*qi+pr*pr+pi*pi)/NX;
   }
   for(int k=0;k<N;k++)for(int i=0;i<n;i++){
    int j=k*n+i;
    double e=(.5*v[j]*v[j]+.5*right[i]*pow(a[j+(i<n-1)]-a[j],2)+(FREE?.5:.125)*u[j]*acc[j])*volume[i]*4*M_PI/N;
    E+=e;if((i+.5)*h<100)I+=e;
   }
   printf("%d %.13g %.13g %.13g %.13g %.13g %.13g %.13g\n",t/stride*100,J,Q,S,E,I,4*(ii[0]*dr[0]-rr[0]*di[0])/B,4*(ii[1]*dr[1]-rr[1]*di[1])*m/(B*m1));
   if(!isfinite(E+I+J+Q+S))exit(3);
  }
  a.swap(b);
 }
}
int main(int argc,char**argv){
 int T=atoi(argv[1]),L=atoi(argv[4]),b=atoi(argv[6]),mod=atoi(argv[7]);
 double h=atof(argv[2]),dt=atof(argv[3]),W=atof(argv[5]);
 auto fn=(mod==0?run<1,false>:mod==1?run<25,true>:run<25,false>);
 fn(T,h,dt,L,W,b,mod);
}
