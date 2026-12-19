// Independent real five-counter reference. All fields live on every counter site.
#include <iostream>
#include <iomanip>
#include <complex>
#include <array>
#include <vector>
#include <cmath>
using namespace std;
using Z=complex<double>;using V=vector<double>;
constexpr double K=.20890894205034952,C=12*(1+K);
int mod(int x,int n){return (x%n+n)%n;}
int main(){
 int m,n,end,top,X;double g,amp,q,v,width,a1,a2;
 cin>>m>>n>>end>>top>>X>>g>>amp>>q>>v>>width>>a1>>a2;
 Z cell[5];for(Z&x:cell){double a,b;cin>>a>>b;x=Z(a,b);}
 int N=m*m*n*5;
 vector<array<int,18>> adj(N);
 V u(N),p(N),P(N),S(N),b(N),w(N),M(N),J(N),B(N),R(N);
 auto id=[&](int a,int b,int c,int k){return 5*(mod(b,m)+m*(mod(c,m)+m*mod(a,n)))+mod(k,5);};
 auto d=[](int j,int m){return j<=m/2?j:j-m;};
 for(int a=0;a<n;a++)for(int b=0;b<m;b++)for(int c=0;c<m;c++)for(int k=0;k<5;k++){
  int i=id(a,b,c,k),x=X?a:b,l=0;
  for(int j:{1,4,5})for(int h:{j,-j}){
    adj[i][l++]=id(a+h,b,c,k);adj[i][l++]=id(a,b+h,c,k);adj[i][l++]=id(a,b,c+h,k+h*x);
  }
  double A=.2*d(a,n),D=.2*d(b,m),E=.2*d(c,m),t=.2*v;
  Z z=polar(amp,d(a,n)*q+2*M_PI*k/5)*cell[x%5]*double((top&&(a+b+c)%2)?-1:1);
  u[i]=z.real()*exp(-(A*A+D*D+E*E)/(2*width*width));
  p[i]=(z*Z(a1,a2)).real()*exp(-((A+t)*(A+t)+D*D+E*E)/(2*width*width));
 }
 auto L=[&](const V&f,int i){
   double s=0.;for(int j=0;j<6;j++)s+=K*(f[i]-f[adj[i][j]])+f[i]-f[adj[i][12+j]];return s;
 };
 auto mean=[&](const V&f,V&r){for(int i=0;i<N;i+=5){
   double x=0.;for(int j=0;j<5;j++)x+=f[i+j];
   for(int j=0;j<5;j++)r[i+j]=.2*x;
 }};
 cout<<setprecision(17);
 for(int t=0;t<=end;t++){
  mean(u,P);
  if(t%8==0||t==1||t==2){
   Z phase[5];for(int k=0;k<5;k++)phase[k]=polar(.4,-2*M_PI*k/5);
   double power=0,action=0,q0=0,rms=0;
   vector<Z> y(N/5),last(N/5);Z mom[3]={};
   for(int i=0;i<N;i+=5){
    int j=i/5;
    for(int k=0;k<5;k++){y[j]+=u[i+k]*phase[k];last[j]+=p[i+k]*phase[k];}
    power+=norm(y[j]);action+=imag(conj(y[j])*last[j]);q0+=P[i];rms+=P[i]*P[i];
   }
   for(int i=0;i<N;i+=5)for(int d=0;d<3;d++){
    int j=i/5,k=adj[i][12+d]/5;
    mom[d]+=(conj(y[j])*last[k]-conj(last[j])*y[k])/Z(0,2);
   }
   cout<<t<<" "<<power<<" "<<action<<" "<<q0<<" "<<rms;
   for(auto z:mom)cout<<" "<<z.real()<<" "<<z.imag();
   cout<<"\n";
  }
  if(t==end)break;
  for(int i=0;i<N;i++){
    S[i]=P[i]-L(P,i)/C;w[i]=u[i]-P[i]+S[i];b[i]=S[i]/sqrt(1+S[i]*S[i]);
  }
  for(int i=0;i<N;i++){
    double a=0,h=0;
    for(int j=0;j<12;j++){
      int l=adj[i][j];double c=K*(j<6?.8:.2),diff=w[i]-w[l];
      a+=.5*c*diff*diff;h+=c*(b[i]+b[l])*diff;
    }
    M[i]=a;J[i]=h;
  }
  mean(J,B);mean(M,R);
  for(int i=0;i<N;i++)R[i]=g*(B[i]+R[i]/pow(1+S[i]*S[i],1.5))-pow(S[i],5);
  double f=.2*log(t%4==0||t%4==3?84.79318771573914:35.209983648649875)-.8;
  for(int i=0;i<N;i++)p[i]=2*u[i]-p[i]+.04*(f*u[i]-L(u,i)+g*(J[i]-B[i])+R[i]-L(R,i)/C);
  u.swap(p);
 }
}
