#include <vector>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
int main(){
int n,r;
double aspect,A,radius;
cout<<setprecision(16);
while(cin>>n>>r>>aspect>>A>>radius){
 const double pi=acos(-1.),alpha=.1,h=1./n,B=pi*r/6,lambda=aspect*pow(2*n*n*sin(pi*r/(12*n*n)),2);
 int L=ceil(radius*n/sqrt(.1+abs(B)/3)),N=2*L+1,M=N*N;
 vector<C> u(M),f(M),g(N);
 for(int i=0;i<N;i++){
    g[i]=polar(1.,B*h*h*(i-L)/2);
    if(i>0 && i<N-1)for(int j=1;j<N-1;j++)u[i*N+j]=A*exp(-.5*(.1+.35*abs(B))*h*h*((i-L)*(i-L)+(j-L)*(j-L)));
 }
 auto op=[&](int i,int j){
    int z=i*N+j;
    return ((4.*u[z]-conj(g[j])*u[z+N]-g[j]*u[z-N]-g[i]*u[z+1]-conj(g[i])*u[z-1])/(h*h)
       -alpha*log(max(norm(u[z]),1e-95))*u[z]);
 };
 double val=0,err=1;
 int steps=0; f=u;
 while(err>2e-8 && steps<70000){
   val=real(op(L,L))/A;
   err=0.;
   for(int i=1;i<N-1;i++)for(int j=1;j<N-1;j++){
      int z=i*N+j;C d=op(i,j)-val*u[z];
      f[z]=u[z]+.85*(u[z]-f[z])-.16*h*h*d;err=max(err,abs(d)/A);
   }
   u.swap(f);steps++;
 }
 double I=0,X=0,H=0,w2=val+1+alpha+lambda;
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){
   int z=i*N+j;double W=norm(u[z]);
   I+=W;X+=W*pow((i-L)*h,2);
   H+=(w2+1+2*alpha+lambda-alpha*log(max(W,1e-95)))*W;
   if(i+1<N)H+=norm(conj(g[j])*u[z+N]-u[z])/(h*h);
   if(j+1<N)H+=norm(g[i]*u[z+1]-u[z])/(h*h);
 }
 cout<<n<<" "<<r<<" "<<aspect<<" "<<A<<" "<<steps<<" "<<err<<" "<<sqrt(w2)<<" "<<sqrt(X/I)<<" "<<.5*H*h*h*sqrt(pi/alpha)<<" "<<I*h*h*sqrt(pi/alpha)<<"\n";
}
}
