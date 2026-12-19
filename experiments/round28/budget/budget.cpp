// Adapted round27/continuum/spectral.cpp. Extended diagnostics and input masks.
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
template<int N>void run(int d,double q,double h,double e,int block,int T,int mask){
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
 for(int l=0;l<=T*d;l++){
  if(l%(20*d)==0){
   a=u;fft.forward(a.data());double E=0,Q=0,H=0;
   for(int i=0;i<M;i++){
    double z=norm(u[i]);
    E+=norm(v[i])+(1.3-.1*log(max(z,1e-300)))*z+D[i]*norm(a[i])/M;
    Q+=2*imag(conj(u[i])*v[i]);
    if(min(i/N,N-i/N)>=N/2-1 || min(i%N,N-i%N)>=N/2-1)H+=norm(a[i])/M;
   }
   b=v;fft.forward(b.data());
   Z phase=a[0]/abs(a[0]);
   // Channels are pump, A,B,C,I,F and remaining labels.
   double channels[7][5]={};
   for(int i=0;i<M;i++){
    int r=i/N,m=i%N;
    if(r>N/2)r-=N;
    if(m>N/2)m-=N;
    int j=((N-r)%N)*N+(N-m)%N;
    Z U=a[i]/double(M),P=b[i]/double(M),Y=a[j]/double(M);
    if(r<0){r=-r;m=-m;}
    int k= r==0&&m==0?0:r==1&&m==1?1:r==3&&m==-1?2:r==2&&m==3?3:r==4&&m==0?4:r==6&&m==3?5:6;
    auto c=channels[k];
    c[0]+=norm(U);
    c[1]+=norm(P)+(1.2+D[i])*norm(U);
    c[2]+=2*imag(conj(U)*P);
    c[3]+=norm(P-I*O*U)+D[i]*norm(U);
    c[4]+=norm(P-I*O*U)+D[i]*norm(U)-.05*norm(U*conj(phase)+conj(Y)*phase-(i==0?2.:0.));
   }
   cout<<l/d<<" "<<abs(a[4*N])/M<<" "<<abs(a[6*N+3])/M<<" "<<E/M<<" "<<Q/M<<" "<<H/M;
   for(auto& channel:channels)for(double val:channel)cout<<" "<<val;
   cout<<"\n";
  }
  if(l==T*d)break;
  step(c/d);step((1-2*c)/d);step(c/d);
 }
}
int main(){
 cout<<setprecision(16);
 int N,d,b,T,mask;double q,h,e;
 while(cin>>N>>d>>q>>h>>e>>b>>T>>mask){
  if(N==32)run<32>(d,q,h,e,b,T,mask);
  else if(N==64)run<64>(d,q,h,e,b,T,mask);
  else run<16>(d,q,h,e,b,T,mask);
 }
}
