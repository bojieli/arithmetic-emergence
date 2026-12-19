// Exact spherical integration on a periodic trigonometric polynomial by Parseval.
// The DFT is only a way to avoid an O(n^6) double sum.
#include <iostream>
#include <iomanip>
#include <vector>
#include <complex>
#include <algorithm>
#include <cassert>
#include <cmath>
using namespace std;using Z=complex<double>;
constexpr int N=128,V=N*N*N;
constexpr double pi=3.14159265358979323846;
Z rot[N];
int rev[N];
void line(Z*a,int stride){
 Z b[N];
 for(int j=0;j<N;j++)b[rev[j]]=a[j*stride];
 for(int span=1;span<N;span*=2){
   for(int i=0;i<N;i+=span*2)for(int j=0;j<span;j++){
     Z q=b[i+j],t=rot[j*(N/(2*span))]*b[i+j+span];
     b[i+j]=q+t;b[i+j+span]=q-t;
   }
 }
 for(int j=0;j<N;j++)a[j*stride]=b[j];
}
void dft(vector<Z>&a){
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)line(&a[(i*N+j)*N],1);
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)line(&a[(i*N)*N+j],N);
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)line(&a[i*N+j],N*N);
}
int ix(int i,int j,int k){return (((i+N)%N*N+(j+N)%N)*N+(k+N)%N);}
int main(){
 for(int i=0;i<N;i++){
    rot[i]=polar(1.,2*pi*i/N);
    for(int j=N/2,t=i;j;j/=2,t/=2)rev[i]+=(t%2)*j;
 }
 int L=120,M=24;
 assert(4*M<N);
 double rad=4.,unit=2*pi/L;
 vector<Z> kernel(V),U(V),P(V);
 for(int i=-2*M;i<=2*M;i++)for(int j=-2*M;j<=2*M;j++)for(int k=-2*M;k<=2*M;k++){
    double f=unit*sqrt(i*i+j*j+k*k),z=rad*f;
    kernel[ix(i,j,k)]=4*pi*pow(rad/L,3)*(z?(sin(z)-z*cos(z))/pow(z,3):1./3);
 }
 double v0=kernel[0].real(),v1=kernel[ix(3,-8,7)].real();
 dft(kernel);
 double e=0,a0=0,a1=0;
 for(int i=0;i<V;i++){
   e=max(e,abs(imag(kernel[i])));a0+=kernel[i].real();
   int x=i/(N*N),y=(i/N)%N,z=i%N;
   a1+=kernel[i].real()*rot[(3*x-8*y+7*z+8*N)%N].real();
 }
 assert(e<1e-11&&abs(a0/V-v0)<1e-13&&abs(a1/V-v1)<1e-13);
 double wave,s,mu,mx,c2,mass,shift,x,blend;
 while(cin>>wave>>s>>mu>>mx>>c2>>mass>>shift>>x>>blend){
   fill(U.begin(),U.end(),Z{});fill(P.begin(),P.end(),Z{});
   double norm0=0,charge0=0;
   for(int i=-M;i<=M;i++)for(int j=-M;j<=M;j++)for(int k=-M;k<=M;k++){
      double a=i*unit,b=j*unit,z=k*unit;
      double omega=sqrt(mass*mass+c2*(a*a+b*b+z*z));
      double ph=30*(sqrt(mx*mx+c2*a*a)+sqrt(mx*mx+c2*b*b)+sqrt(mu*mu+c2*z*z)-omega)+z*(shift+x);
      Z F=polar(exp(-.25*((a*a+b*b)/.09+pow((z-wave)/s,2))),(1-blend)*ph+blend*z*x);
      int pos=ix(i,j,k);U[pos]=F;P[pos]=omega*F;
      norm0+=norm(F);charge0+=omega*norm(F);
   }
   dft(U);dft(P);
   double I=0,Q=0,masscheck=0;
   for(int i=0;i<V;i++){
     I+=norm(U[i])*kernel[i].real();
     Q+=(conj(U[i])*P[i]).real()*kernel[i].real();
     masscheck+=norm(U[i]);
   }
   assert(abs(masscheck/(V*norm0)-1)<1.e-9);
   cout<<setprecision(17)<<I/(V*norm0)<<" "<<Q/(V*charge0)<<endl;
 }
}
