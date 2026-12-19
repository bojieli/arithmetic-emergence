#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
constexpr double B=.95;
inline void graph(const double*x,double*y,int n){
 for(int j=0;j<5;j++){
  auto a=x+j*n,b=x+(j+1)%5*n,d=x+(j+4)%5*n;
  for(int i=0;i<n;i++)y[j*n+i]=(2*a[i]-b[i]-d[i])*.125;
 }
}
inline void apply(const double*x,double*F,int n,double h){
 for(int j=0;j<5;j++){
  auto a=x+j*n,b=x+(j+1)%5*n,d=x+(j+4)%5*n;
  for(int i=2;i<n-2;i++)F[j*n+i]=(B/(12*h*h))*(16*(a[i-1]+a[i+1])-a[i-2]-a[i+2]-30*a[i])-.125*(2*a[i]-b[i]-d[i]);
 }
}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=h/atoi(argv[2]),c=sqrt(B);
 int n=round(768/h),N=5*n,M=5*N,L=round(296/dt);
 vector<double> q(M),p(M),acc(M),a(n),mean(n),mu(N),mv(N),u2(N),uv(N),m2(N),muv(N),table(296*128+1);
 if(fread(table.data(),8,table.size(),stdin)!=table.size())return 1;
 for(int i=0;i<n;i++){
  double X=(i-n/2)*h,G=exp(-.5*X*X/144);
  for(int j=0;j<5;j++)for(int k=1;k<=2;k++){
   double t=2*M_PI*j*k/5,m=sqrt((1-cos(2*M_PI*k/5))/4);
   q[j*n+i]+=G*cos(t);p[j*n+i]+=m*G*sin(t);
  }
 }
 auto eval=[&](double T){
  for(int i=0;i<n;i++){
   double z=clamp((T-(i-n/2)*h/c)*128,0.,double(table.size()-1));
   int b=min(int(z),int(table.size())-2);
   a[i]=table[b]+(z-b)*(table[b+1]-table[b]);
   mean[i]=(q[N+i]+q[N+n+i]+q[N+2*n+i]+q[N+3*n+i]+q[N+4*n+i])*.2;
  }
  auto u=q.data(),v=q.data()+N;
  for(int j=0;j<5;j++)for(int i=0;i<n;i++){
   int k=j*n+i;
   u2[k]=u[k]*u[k];uv[k]=u[k]*(v[k]-mean[i]);
  }
  graph(u,mu.data(),n);graph(v,mv.data(),n);graph(u2.data(),m2.data(),n);graph(uv.data(),muv.data(),n);
  for(int b=0;b<5;b++)apply(u+b*N,acc.data()+b*N,n,h);
  for(int j=0;j<5;j++)for(int i=0;i<n;i++){
   int k=j*n+i;
   acc[N+k]-=a[i]*(u[k]*mu[k]+.5*m2[k]);
   acc[2*N+k]-=2*a[i]*mean[i]*mu[k];
   acc[3*N+k]-=a[i]*(u[k]*mv[k]+(v[k]-mean[i])*mu[k]+muv[k]);
   acc[4*N+k]-=.5*a[i]*a[i]*u[k]*m2[k];
  }
 };
 auto record=[&](){
  for(int j=0;j<25;j++)fwrite(&q[j*n+n/2],8,1,stdout);
 };
 double C1=1/(2-cbrt(2.));
 eval(0);record();
 for(int l=0;l<L;l++){
  double time=l*dt;
  for(int r=0;r<3;r++){
   double step=(r==1?1-2*C1:C1)*dt;
   for(int i=0;i<M;i++){p[i]+=.5*step*acc[i];q[i]+=step*p[i];}
   time+=step;eval(time);
   for(int i=0;i<M;i++)p[i]+=.5*step*acc[i];
  }
  if(!((l+1)%lround(.125/dt)))record();
 }
}
