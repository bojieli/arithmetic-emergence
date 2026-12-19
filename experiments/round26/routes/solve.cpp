#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>
using namespace std;
using C=complex<double>;
const C I(0,1);
int main(){
 int N,d,block;double eps;
 cout<<setprecision(16);
 while(cin>>N>>d>>eps>>block){
 double dt=1./d,h=12./N,om=sqrt(1.3),pi=acos(-1.);
 auto w=[&](int k){return sqrt(1.3+pow(2*sin(pi*k/N)/h,2));};
 vector<C>A(N),B(N),D(N),mask(N),out(N),u(N),p(N),f(N),res(9);
 for(int j=0;j<N;j++){double t=2*pi*j/N;A[j]=polar(1.,t);B[j]=polar(1.,4*t);D[j]=polar(1.,2*t);mask[j]=polar(1.,block*t);out[j]=polar(1.,-7*t);}
 for(int a:{-1,1})for(int b:{-1,1})for(int c:{-1,1}){
 for(int j=0;j<N;j++){
 u[j]=1.+eps*(double(a)*A[j]+double(b)*B[j]+double(c)*D[j]);
 p[j]=I*(om+eps*(w(1)*a*A[j]+w(4)*b*B[j]+w(2)*c*D[j]));
 }
 auto force=[&](){
 C z=0,y=0;
 for(int j=0;j<N;j++){
 f[j]=(u[(j+1)%N]-2.*u[j]+u[(j+N-1)%N])/(h*h)-(1.3-.1*log(max(1e-100,norm(u[j]))))*u[j];
 if(block){z+=conj(mask[j])*f[j];y+=mask[j]*f[j];}
 }
 if(block)for(int j=0;j<N;j++)f[j]-=(z*mask[j]+y*conj(mask[j]))/double(N);
 };
 force();
 for(int step=1;step<=8*d;step++){
 for(int j=0;j<N;j++){p[j]+=.5*dt*f[j];u[j]+=dt*p[j];}
 force();
 for(int j=0;j<N;j++)p[j]+=.5*dt*f[j];
 if(step%d==0){
 C val=0;for(int j=0;j<N;j++)val+=u[j]*out[j];
 res[step/d]+=val*(double(a*b*c)/(8*N*eps*eps*eps))*polar(1.,-om*step/d);
 }
 }
 }
 for(int t=1;t<=8;t++)cout<<res[t].real()<<" "<<res[t].imag()<<" ";
 cout<<"\n";
 }
}
