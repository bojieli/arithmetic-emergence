#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std;
constexpr int N=125,L=256,S=N*L;
constexpr double h=.25;
int idx[N][4],orb[N][5];
double launch[2][2][N],coef[5];
void run(int mode,double width,int both,int enabled,int div,double dt){
 double A=.02/div;
 vector<double>u(S),v(S),s(S),w(S),p(S),z(S),m(L);
 for(int j=0;j<N;j++)for(int i=0;i<L;i++){
   double x=(i-L/2)*h;
   double a=A*exp(-x*x/(2*width*width));
   u[j*L+i]=a*(launch[0][0][j]+both*launch[1][0][j]);
   v[j*L+i]=a*(launch[0][1][j]+both*launch[1][1][j]);
 }
 long double J0=0,Q=0,B=0,err=0,peak=0,a=0,b=0;
 double lo=1,stiff=1,peakstrain=0;
 for(int t=0;t<=lround(20/dt);t++){
   fill(m.begin(),m.end(),0.);
   for(int j=0;j<N;j++){
     auto x=u.data()+j*L;
     auto r=s.data()+j*L;
     for(int i=0;i<L;i++){
        int l=j*L+i;
        w[l]=x[i]*(2+x[i]);
        r[i]=(x[(i+1)%L]-x[i])/h;
        m[i]+=r[i]*r[i];
     }
   }
   for(double &v:m)v/=N;
   for(int j=0;j<N;j++){
     auto a=u.data()+orb[j][1]*L;auto c=u.data()+orb[j][2]*L;
     auto d=u.data()+orb[j][3]*L;auto e=u.data()+orb[j][4]*L;
     for(int i=0;i<L;i++){
       int l=j*L+i;
       z[l]=coef[1]*(a[i]-e[i])+coef[2]*(c[i]-d[i]);
       double ds=s[l]*s[l],q=.95-.5*enabled*(ds-m[i]);
       peakstrain=max(peakstrain,abs(s[l]));
       lo=min(lo,q);stiff=min(stiff,q-enabled*ds);
       p[l]=q*s[l];
     }
   }
   double J=0,T=0,G=0;
   for(int j=0;j<N;j++){
     auto d=w.data()+idx[j][0]*L;auto e=w.data()+idx[j][1]*L;
     auto f=w.data()+idx[j][2]*L;auto g=w.data()+idx[j][3]*L;
     auto x=u.data()+j*L;auto r=v.data()+j*L;auto P=p.data()+j*L;
     auto R=z.data()+j*L;
     for(int i=0;i<L;i++){
       int l=j*L+i;
       double force=(1+x[i])*(4*w[l]-d[i]-e[i]-f[i]-g[i])/16;
       double acc=(P[i]-P[(i+L-1)%L])/h-force;
       double next=t?2*x[i]-r[i]+dt*dt*acc:x[i]+dt*(r[i]+.5*dt*acc);
       r[i]=next;
       J-=.5*R[i]*(next-x[i])/dt;
       T+=.5*R[i]*force;
       G-=.25*enabled*(R[(i+1)%L]-R[i])/h*s[l]*(s[l]*s[l]-m[i]);
     }
   }
   if(!t)J0=J;
   else{Q+=dt*T;B+=dt*G;}
   peak=max(peak,abs((Q+B)/J0));
   a=max(a,abs(Q/J0));b=max(b,abs(B/J0));
   err=max(err,abs((J-J0-Q-B)/J0));
   u.swap(v);
 }
 printf("%d %.3g %d %d %d %.5g %.12Lg %.12Lg %.12Lg %.7Lg %.10g %.10g %.10g\n",mode,width,both,enabled,div,dt,peak,a,b,err,lo,stiff,peakstrain);fflush(stdout);
}
int main(){
 for(int j=0;j<5;j++)for(int k=1;k<=2;k++)coef[j]+=.4*k*sin(2*M_PI*j*k/5);
 if(fread(idx,sizeof(idx),1,stdin)!=1)return 1;
 puts("mode width both correction div dt total internal gradient residual min_q min_lower_hessian max_s");
 for(int mode=0;mode<2;mode++){
   if(fread(orb,sizeof(orb),1,stdin)!=1||fread(launch,sizeof(launch),1,stdin)!=1)return 1;
   for(double w:{.5,4.})for(int both:{0,1})for(int corr:{0,1}){
    for(int d:{1,2,4,8,16})run(mode,w,both,corr,d,.025);
    if(w<1)run(mode,w,both,corr,1,.0125);
   }
 }
}
