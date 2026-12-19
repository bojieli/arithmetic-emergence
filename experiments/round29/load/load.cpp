// Adapted round28/budget/budget.cpp. Branching passive loads.
#include <cmath>
#include <complex>
#include <vector>
#include <algorithm>
#include <iostream>
#include <iomanip>
using namespace std;
using Z=complex<double>;
const Z I(0,1);
const double tau=6.2831853071795864769,O=sqrt(1.2);
template<int N> struct FFT{
 Z root[N];
 int rev[N];
 FFT(){
  for(int j=0;j<N;j++){
   root[j]=polar(1.,-tau*j/N);
   int b=0;for(int k=1;k<N;k*=2)b=b*2+!!(j&k);
   rev[j]=b;
  }
 }
 void rows(Z*x){
  for(int j=0;j<N;j++,x+=N){
   for(int k=0;k<N;k++)if(k<rev[k])swap(x[k],x[rev[k]]);
   for(int r=1;r<N;r*=2)
    for(int a=0;a<N;a+=2*r)
     for(int k=0;k<r;k++){
      Z u=x[a+k],v=root[k*N/(2*r)]*x[a+r+k];
      x[a+k]=u+v;x[a+r+k]=u-v;
     }
  }
 }
 void forward(Z*x){
  rows(x);
  for(int j=0;j<N;j++)for(int k=0;k<j;k++)swap(x[j*N+k],x[k*N+j]);
  rows(x);
 }
 void back(Z*x){
  for(int i=0;i<N*N;i++)x[i]=conj(x[i]);
  forward(x);
  for(int i=0;i<N*N;i++)x[i]=conj(x[i])/double(N*N);
 }
};
template<int N>void run(int d,double q,double h,double e,int block,int T,int mask,int branch){
 // physical indices (j,s), Fourier indices (r,m)
 int M=N*N;
 FFT<N> fft;
 vector<Z> u(M,1),v(M,I*O),a(M),b(M),f(M);
 vector<double>D(M);
 auto sq=[](double x){return x*x;};
 for(int i=0;i<M;i++){
  int j=i/N,s=i%N;
  D[i]=sq(h*min(j,N-j))+sq(q*min(s,N-s));
  for(auto label:{pair{1,1},pair{3,-1},pair{2,3}}){
   int r=label.first,m=label.second;
   if(!(mask&(1<<r)))continue;
   double k=sq(h*r)+sq(q*m),w=sqrt(k+2.3-sqrt(5.29+4.8*k)),g=.1/(k-w*w+2*O*w-.1);
   Z z=polar(1.,tau*(r*s+m*j)/N);
   u[i]+=e*(z+g*conj(z));
   v[i]+=I*e*((O+w)*z+(O-w)*g*conj(z));
  }
 }
 auto step=[&](double t){
  for(int i=0;i<M;i++)a[i]=u[i]+=.5*t*v[i];
  fft.forward(a.data());
  for(int i=0;i<M;i++)a[i]*=-D[i];
  fft.back(a.data());
  Z x=0,y=0;
  for(int i=0;i<M;i++){
   f[i]=a[i]+(.1*log(max(1e-300,norm(u[i])))-1.2)*u[i];
  }
  if(block){
   // Suppress both components of (4,0) and its opposite.
   for(int s=0;s<N;s++){
    Z z=polar(1.,tau*4*s/N),sum=0;
    for(int j=0;j<N;j++)sum+=f[j*N+s];
    x+=sum*conj(z);y+=sum*z;
   }
   for(int s=0;s<N;s++){
    Z z=polar(1.,tau*4*s/N),c=(x*z+y*conj(z))/double(M);
    for(int j=0;j<N;j++)f[j*N+s]-=c;
   }
  }
  for(int i=0;i<M;i++){v[i]+=t*f[i];u[i]+=t*.5*v[i];}
 };
 double c=1/(2-cbrt(2.));
 auto advance=[&](){step(c/d);step((1-2*c)/d);step(c/d);};
 double W=0,J=0,WF=0;
 auto report=[&](int t,int mode,double rate){
   a=u;b=v;fft.forward(a.data());fft.forward(b.data());
   double E=0,Q=0,H=0,P=0,F=0,L=0,ampl=0;
   for(int i=0;i<M;i++){
    double z=norm(u[i]);
    double Hk=(norm(b[i])+(1.2+D[i])*norm(a[i]))/sq(M);
    E+=Hk+(.1-.1*log(max(z,1e-300)))*z/M;
    Q+=2*imag(conj(u[i])*v[i])/M;
    if(i==0)P=Hk;
    if(i==4*N||i==(N-4)*N)H+=Hk;
    if(i==6*N+3||i==(N-6)*N+N-3)F+=Hk;
    if(i==6*N+3)ampl=abs(a[i])/M;
    if(min(i/N,N-i/N)>=N/2-1 || min(i%N,N-i%N)>=N/2-1)L+=Hk;
   }
   cout<<t<<" "<<mode<<" "<<rate<<" "<<W<<" "<<J<<" "<<WF<<" "<<E<<" "<<Q<<" "<<P<<" "<<H<<" "<<F<<" "<<ampl<<" "<<L<<"\n";
 };
 report(0,-1,0);
 for(int t=1;t<=T;t++){
   for(int i=0;i<d;i++)advance();
   if(t!=T && !(branch && t==640))continue;
   auto U=u,V=v;
   for(auto choice:{pair{0,0.},pair{1,.05},pair{2,.05},pair{3,.05},pair{1,.01},pair{1,.2}}){
     int mode=choice.first;double rate=choice.second;
     // The patch does not preserve the blocked subspace.
     if(block&&mode==2)continue;
     if((!branch||t!=T)&&rate!=.05&&mode!=0)continue;
     u=U;v=V;W=0;J=0;WF=0;
     vector<double>fac(M);
     for(int i=0;i<M;i++){
       int r=i/N,m=i%N;
       double weight=0;
       if(mode==1)weight=(i==6*N+3||i==(N-6)*N+N-3);
       if(mode==2)weight=pow(cos(tau*r/(2*N))*cos(tau*m/(2*N)),8);
       if(mode==3)weight=sq(sin(tau*r/(2*N))/sin(tau*6/(2*N)));
       fac[i]=exp(-weight*rate/(2*d));
     }
     auto damp=[&](){
       if(mode==0)return;
       bool fourier=mode!=2;
       if(fourier){a=u;b=v;fft.forward(a.data());fft.forward(b.data());}
       double scale=fourier?1/sq(M):1./M;
       double dw=0,dj=0;
       for(int i=0;i<M;i++){
         double k=fac[i];
         if(k==1)continue;
         Z x=fourier?a[i]:u[i],y=fourier?b[i]:v[i];
         double w=(1-k*k)*norm(y)*scale;
         dw+=w;dj+=2*(1-k)*imag(conj(x)*y)*scale;
         if(fourier&&(i==6*N+3||i==(N-6)*N+N-3))WF+=w;
         if(fourier)b[i]*=k;else v[i]*=k;
       }
       W+=dw;J+=dj;
       if(fourier){fft.back(b.data());v=b;}
     };
     report(t,mode,rate);
     for(int l=1;l<=80*d;l++){
       damp();advance();damp();
       if(l%(20*d)==0)report(t+l/d,mode,rate);
     }
   }
   u=U;v=V;W=0;J=0;WF=0;
 }
}
int main(){
 cout<<setprecision(16);
 int N,d,b,T,mask,branch;double q,h,e;
 while(cin>>N>>d>>q>>h>>e>>b>>T>>mask>>branch){
  if(N==32)run<32>(d,q,h,e,b,T,mask,branch);
  else run<64>(d,q,h,e,b,T,mask,branch);
 }
}
