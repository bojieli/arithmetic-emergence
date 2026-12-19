#include <array>
#include <cmath>
#include <cstdio>
#include <complex>
#include <algorithm>
using namespace std;
#ifndef REAL
#define REAL double
#endif
using R=REAL;
using Z=complex<R>;
constexpr int N=625;
using V=array<R,N>;
const R K=.20890894205034952L,C=12*(1+K),U=84.79318771573914L,B=35.209983648649875L,step=.04L;
const R delta=2*acos(R(-1))/5;
int mod(int x){return (x%5+5)%5;}
int id(int x,int y,int w,int z){return ((mod(x)*5+mod(y))*5+mod(w))*5+mod(z);}
R fp(int n){return R(.2L)*log((n%4==0||n%4==3)?U:B)-R(.8L);}
void avg(const V&x,V&m){for(int i=0;i<N;i+=5){R a=0;for(int j=i;j<i+5;j++)a+=x[j];for(int j=i;j<i+5;j++)m[j]=a/5;}}
struct Model{
 int q;
 array<array<int,6>,N> edge;
 array<Z,N> psi;
 R lam=(5-sqrt(R(5)))/2,norm2=0;
 Model(int twist):q(twist){
  for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++)for(int z=0;z<5;z++){
   int i=id(x,y,w,z);
   edge[i]={id(x+1,y,w,z),id(x-1,y,w,z),id(x,y+1,w,z+q*x),id(x,y-1,w,z-q*x),id(x,y,w+1,z),id(x,y,w-1,z)};
   R chi=(q&&y)?(sqrt(R(5))-1)/4:1;
   psi[i]=polar(chi,delta*mod(q?2*(z-q*x*y):2*z+y));
   norm2+=norm(psi[i]);
  }
  for(int i=0;i<N;i++){
   Z l=0;
   for(int j:edge[i])l+=psi[i]-psi[j];
   if(abs(l-lam*psi[i])>1e-13)abort();
  }
 }
 void run(int a,int b,int d,R g,R amp,R probe,int spin,R phase,R bias,R beta){
  R e=R(1)/d,k=K*e*e,m00=1,m01=0,m10=0,m11=1;
  for(int n=0;n<4;n++){
   R c=2+step*(fp(n)-k*lam);
   R x=c*m00-m10,y=c*m01-m11;
   m10=m00;m11=m01;m00=x;m01=y;
  }
  R angle=spin*acos((m00+m11)/2);
  Z past=(polar(R(1),angle)-m00)/m01;
  if(abs(m10+m11*past-polar(R(1),angle)*past)>1e-12)abort();
  V u{},p{},mean,s,v,bs,J,r,pu,M;
  for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++)for(int z=0;z<5;z++){
   int i=id(x,y,w,z);
   R ab=amp*((x==a&&y==0)*cos(delta*z)+(y==b)*cos(delta*mod(z+w)))+bias;
   Z wave=probe*polar(R(1),phase)*psi[i];
   u[i]=ab+wave.real();p[i]=ab+(wave*past).real();
  }
  auto lap=[&](const V& a,int i){R sum=0;for(int j:edge[i])sum+=a[i]-a[j];return k*sum;};
  R peak=0;
  for(R y:p)peak=max(peak,e*abs(y));
  for(int n=0;n<=32*d;n++){
   for(R y:u)peak=max(peak,e*abs(y));
   if(peak>1)abort();
   if(n==1||n==2*d||n==4*d||n==8*d||n==16*d||n==32*d){
    R neutral[5]={};Z clock[5]={};
    for(int i=0;i<N;i++){
     int w=i/5%5;
     neutral[w]+=u[i]/125;
     clock[w]+=R(10)*u[i]*conj(psi[i])/norm2;
    }
    double line[18]={double(n),double(peak),double(angle)};
    for(int j=0;j<5;j++){
     line[3+j]=neutral[j];line[8+j]=clock[j].real();line[13+j]=clock[j].imag();
    }
    fwrite(line,8,18,stdout);
   }
   if(n==32*d)break;
   avg(u,mean);
   for(int i=0;i<N;i++){
    R a=lap(mean,i)/C;
    s[i]=mean[i]-a; v[i]=u[i]-a;bs[i]=s[i]/sqrt(1+s[i]*s[i]);
   }
   for(int i=0;i<N;i++){
    R m=0,l=0;
    for(int j:edge[i]){R t=v[i]-v[j];m+=t*t;l+=(bs[i]+bs[j])*t;}
    J[i]=k*l;
    R h=sqrt(1+s[i]*s[i]);
    r[i]=g*(J[i]+k*m/(2*h*h*h))-beta*e*e*e*e*s[i]*s[i]*s[i]*s[i]*s[i];
   }
   avg(J,pu);avg(r,M);
   R slope=fp(n);
   for(int i=0;i<N;i++)p[i]=2*u[i]-p[i]+step*(slope*u[i]-lap(u,i)+M[i]-lap(M,i)/C+g*(J[i]-pu[i]));
   u.swap(p);
  }
 }
};
int main(){
 int q,rows;
 while(scanf("%d%d",&q,&rows)==2){
  Model m(q);
  for(int i=0;i<rows;i++){
   int a,b,d,spin;double g,amp,probe,phase,bias,beta;
   if(scanf("%d%d%d%lf%lf%lf%d%lf%lf%lf",&a,&b,&d,&g,&amp,&probe,&spin,&phase,&bias,&beta)!=10)return 1;
   m.run(a,b,d,g,amp,probe,spin,phase,bias,beta);
  }
 }
}
