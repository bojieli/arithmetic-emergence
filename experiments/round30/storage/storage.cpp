// Adapted round29/load/load.cpp. Reversible oscillator receiver.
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
 Z R=0,V=0;double g=0,w=1;int k=6*N+3;
 auto step=[&](double t){
  for(int i=0;i<M;i++)a[i]=u[i]+=.5*t*v[i];
  fft.forward(a.data());
  R+=.5*t*V;
  V+=t*(-sq(w)*R+g*a[k]/double(M));
  for(int i=0;i<M;i++)a[i]*=-D[i];
  a[k]+=g*M*R;
  R+=.5*t*V;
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
 auto report=[&](int t,int scenario){
   a=u;b=v;fft.forward(a.data());fft.forward(b.data());
   double E=0,Q=0,F=0;
   for(int i=0;i<M;i++){
    double z=norm(u[i]);
    double Hk=(norm(b[i])+(1.2+D[i])*norm(a[i]))/sq(M);
    E+=Hk+(.1-.1*log(max(z,1e-300)))*z/M;
    Q+=2*imag(conj(u[i])*v[i])/M;
    if(i==6*N+3)F=Hk;
   }
   double W=norm(V)+sq(w)*norm(R),J=2*imag(conj(R)*V),C=-2*g*real(conj(R)*a[k])/M;
   cout<<scenario<<" "<<t<<" "<<w<<" "<<g<<" "<<W<<" "<<J<<" "<<C<<" "<<E<<" "<<Q<<" "<<F<<"\n";
 };
 report(0,-1);
 for(int i=0;i<T*d;i++)advance();
 auto U=u,P=v;
 double D0=D[6*N+3],w0=O+sqrt(D0+2.3-sqrt(5.29+4.8*D0));
 for(int scenario=0;scenario<=(branch?7:0);scenario++){
   u=U;v=P;R=V=0.;w=w0*(scenario==1?1.01:scenario==2?1.05:1.);
   g=scenario==4?.1:scenario==5?0.:.2;
   k=scenario==3?6*N+N-3:6*N+3;
   for(int l=0;l<=148*d;l++){
     if(l%d==0)report(l/d,scenario);
     if(l==148*d)break;
     if(l==74*d){
       if(scenario==6)g=0.;
       if(scenario==7){for(Z& x:v)x=-x;V=-V;}
     }
     advance();
   }
   if(scenario==7){
     double err=norm(R)+norm(V);
     for(int i=0;i<M;i++)err+=(norm(u[i]-U[i])+norm(v[i]+P[i]))/M;
     cout<<sqrt(err)<<"\n";
   }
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
