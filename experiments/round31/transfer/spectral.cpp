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
template<int N>void run(int d,double q,double h,double e,vector<pair<int,int>> labels,vector<double> phases,int T){
 // physical indices (j,s), Fourier indices (r,m)
 int M=N*N;
 FFT<N> fft;
 vector<Z> u(M,1),v(M,I*O),a(M),b(M),f(M);
 vector<double>D(M);
 auto sq=[](double x){return x*x;};
 for(int i=0;i<M;i++){
  int j=i/N,s=i%N;
  D[i]=sq(h*min(j,N-j))+sq(q*min(s,N-s));
  int count=0;for(auto label:labels){
   int r=label.first,m=label.second;
   if(!r){count++;continue;}
   double k=sq(h*r)+sq(q*m),w=sqrt(k+2.3-sqrt(5.29+4.8*k)),g=.1/(k-w*w+2*O*w-.1);
   Z z=polar(1.,tau*(r*s+m*j)/N+phases[count++]);
   u[i]+=e*(z+g*conj(z));
   v[i]+=I*e*((O+w)*z+(O-w)*g*conj(z));
  }
 }
 fft.forward(u.data());fft.forward(v.data());
 double c=1/(2-cbrt(2.));
 double coeff[]={.5*c,.5*(1-c),c};
 vector<double>cosw[3],sinw[3];
 for(int j=0;j<3;j++)for(double k:D){
    double w=sqrt(k+1.2);
    cosw[j].push_back(cos(w*coeff[j]/d));
    sinw[j].push_back(sin(w*coeff[j]/d)/w);
 }
 auto freewave=[&](int j){
   for(int i=0;i<M;i++){
    Z z=cosw[j][i]*u[i]+sinw[j][i]*v[i];
    v[i]=cosw[j][i]*v[i]-(D[i]+1.2)*sinw[j][i]*u[i];
    u[i]=z;
   }
 };
 auto kick=[&](double dt){
   a=u;fft.back(a.data());
   for(int i=0;i<M;i++)a[i]*=(.1*dt*log(max(1e-300,norm(a[i]))));
   fft.forward(a.data());
    for(int i=0;i<M;i++)v[i]+=a[i];
 };
 freewave(0);
 for(int l=0;l<=T*d;l++){
  if(l%(160*d)==0){
   // Undo the leading half free step only for observations.
   double E=0,Q=0,H=0;
   for(int i=0;i<M;i++){
    a[i]=cosw[0][i]*u[i]-sinw[0][i]*v[i];
    Z p=cosw[0][i]*v[i]+(D[i]+1.2)*sinw[0][i]*u[i];
    E+=(norm(p)+D[i]*norm(a[i]))/M;
    Q+=2*imag(conj(a[i])*p)/M;
    if(min(i/N,N-i/N)>=N/2-1 || min(i%N,N-i%N)>=N/2-1)H+=norm(a[i])/M;
   }
   cout<<l/d<<" ";
   for(int j=0;j<M;j++)if(abs(a[j])/M>1e-12)
      cout<<j/N-(j/N>=N/2?N:0)<<" "<<j%N-(j%N>=N/2?N:0)<<" "<<abs(a[j])/M<<" ";
   cout<<"| ";
   fft.back(a.data());
   for(auto z:a)E+=(1.3-.1*log(max(norm(z),1e-300)))*norm(z);
   cout<<E/M<<" "<<Q/M<<" "<<H/M<<"\n";
  }
  if(l==T*d)break;
  kick(c/d);freewave(1);kick((1-2*c)/d);freewave(1);kick(c/d);freewave(2);
 }
}
int main(){
 cout<<setprecision(16);
 int N,d,T;double q,h,e;
 vector<pair<int,int>> labels(3);vector<double> phases(3);
 cin>>N>>d>>q>>h>>e>>T;
 for(auto &z:labels)cin>>z.first>>z.second;
 for(auto &p:phases)cin>>p;
 if(N==64)run<64>(d,q,h,e,labels,phases,T);
 else run<128>(d,q,h,e,labels,phases,T);
}
