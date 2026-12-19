#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
int main(int argc,char** argv){
 double U=atof(argv[1]),A=.009208151015845567/atof(argv[2]),h=atof(argv[3]),dt=atof(argv[4]),W=70;
 int mode=atoi(argv[5]),n=lround(9600/h)+1,K=lround(1/dt);
 double m2=(2-2*cos(2*M_PI/5))/8,r=(3+sqrt(5.))/2-U*sqrt(5.),C=mode==2?0:(2+4*r)/(4-r);
 vector<double> a(3*n),b(3*n),D(n);
 for(int i=1;i<n;i++){
  double x=i*h;D[i]=1/x;
  a[n+i]=x*A*.5*exp(-.5*x*x/(W*W));b[2*n+i]=-sqrt(m2)*a[n+i];
 }
 for(int t=0;t<=8000*K;t++){
  if(t%(K/10)==0){
   int i=lround(10/h);
   double z[]={a[i]/10,a[n+i]/10,a[2*n+i]/10};fwrite(z,8,3,stdout);
  }
  auto step=[&](int i){
   double B=1+a[i]*D[i],Q=(a[n+i]*a[n+i]+a[2*n+i]*a[2*n+i])*D[i]*D[i];
   for(int k=0;k<3;k++){
    int j=k*n+i;
    double lap=(16*(a[j-1]+a[j+1])-30*a[j]-a[j+2]-(i==1?-a[j]:a[j-2]))/(12*h*h);
    double ac=lap-m2*(k?(B*B+C*Q)*a[j]:(mode==1?0:2*B*Q*i*h));
    b[j]=t?2*a[j]-b[j]+dt*dt*ac:a[j]+dt*(b[j]+.5*dt*ac);
   }
  };
  step(1);for(int i=2;i<n-2;i++)step(i);
  a.swap(b);
 }
}
