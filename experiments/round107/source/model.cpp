#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;
using V=vector<double>; using Z=complex<double>;
constexpr double K=.20890894205034952,C=12*(1+K),dt=.2,A=84.79318771573914,B=35.209983648649875,pi=3.141592653589793;
const double U[]={A,B,-B,-A,-A,-B,B,A};
struct Box{
 int n,M,N;
 vector<array<int,12>> edge;
 V w,p,lw,S,t,G,h,back;
 Box(int n):n(n),M(n*n*n),N(5*M),edge(N),w(N),p(N),lw(N),S(N),t(N),G(N),h(N),back(N){
  for(int i=0;i<N;i++){
   int j=i/5,z=i%5,x=j%n,y=j/n%n,v=j/n/n;
   auto id=[&](int a,int b,int c,int r){return 5*((a+n)%n+n*((b+n)%n+n*((c+n)%n)))+(r%5+5)%5;};
   auto& e=edge[i];int m=0;
   for(int d:{1,-1,5,-5}){
    e[m++]=id(x+d,y,v,z);e[m++]=id(x,y+d,v,z+d*x);e[m++]=id(x,y,v+d,z);
   }
  }
 }
 double L(const V& a,int i){
  auto &e=edge[i];
  return C*.5*a[i]-K*(a[e[0]]+a[e[1]]+a[e[2]]+a[e[3]]+a[e[4]]+a[e[5]])-
   (a[e[6]]+a[e[7]]+a[e[8]]+a[e[9]]+a[e[10]]+a[e[11]]);
 }
 double mean(const V& a,int j){return .2*(a[j]+a[j+1]+a[j+2]+a[j+3]+a[j+4]);}
 // Returns the positive polynomial sum S w Lw and its gradient G.
 double grad(const V& a){
  for(int j=0;j<N;j+=5){
   double u=mean(a,j);
   for(int i=j;i<j+5;i++){p[i]=u;w[i]=a[i]-u;}
  }
  double sum=0;
  for(int j=0;j<N;j+=5){
   double s=p[j]-L(p,j)/C,d=0;
   for(int i=j;i<j+5;i++){
    S[i]=s;lw[i]=L(w,i);t[i]=s*w[i];d+=w[i]*lw[i];
   }
   sum+=s*d;
   for(int i=j;i<j+5;i++)h[i]=.2*d;
  }
  for(int j=0;j<N;j+=5){
   double g=h[j]-L(h,j)/C;
   for(int i=j;i<j+5;i++)back[i]=S[i]*lw[i]+L(t,i);
   double y=mean(back,j);
   for(int i=j;i<j+5;i++)G[i]=g+back[i]-y;
  }
  return sum;
 }
 void verify(){
  V a(N),b(N);double d=0;
  for(int i=0;i<N;i++){a[i]=sin(.13*i)+cos(.37*i);b[i]=cos(.27*i)+.2;}
  grad(a);for(int i=0;i<N;i++)d+=G[i]*b[i];
  cout<<"verify "<<d;
  for(double r:{1e-3,1e-4,1e-5}){
   V x=a,y=a;
   for(int i=0;i<N;i++){x[i]+=r*b[i];y[i]-=r*b[i];}
   cout<<" "<<(grad(x)-grad(y))/(2*r);
  }
  cout<<"\n";
 }
 void run(int id,int steps,double gamma,int r,double q,double amp,double width,double phase,int shift,double v,double re,double im,const V& cell){
  V x(N),b(N),s(N);vector<Z> c(N);
  for(int i=0;i<N;i++){
   int j=i/5,z=i%5,a=j%n,y=j/n%n,u=j/n/n;
   double X=.2*remainder(a,n),Y=.2*remainder(y,n),W=remainder(u-shift,n),w0=.2*W;
   double arg=2*pi*r*z/5+q*W+phase,f=cos(arg),g=sin(arg);
   double scale=amp*cell[a%5]*exp(-.5*(X*X+Y*Y)/(width*width));
   x[i]=scale*exp(-.5*w0*w0/(width*width))*f;
   b[i]=scale*exp(-.5*pow(w0+dt*v,2)/(width*width))*(re*f-im*g);
   s[i]=(a+y+u)%2?-1:1;c[i]=polar(1.,-2*pi*u/n);
  }
  bool linear=gamma<0;
  for(int k=0;k<steps;k++){
   if(gamma>0)grad(x);
   double u=U[k%8],fp=-.8+.2*log(abs(u));
   double sum=0,old=0,nl=0,sp=0,kin=0,sq=0,add=0;
   Z harmonic=0,source=0;
   for(int i=0;i<N;i++){
    double t=x[i],bg=s[i]*u,l=L(x,i);
    double R=linear?0:.2*((bg+t)*log1p(t/bg)-t);
    double j=gamma>0?gamma*G[i]:0.;
    double next=2*t-b[i]+.04*(-l+fp*t+R+j);
    sum+=t;old+=b[i];nl+=R;add+=j;sp+=t*l;sq+=t*t;
    kin+=pow((next-b[i])/.4,2);
    harmonic+=t*c[i];source+=(t*l)*c[i];
    b[i]=next;
   }
   cout<<id<<" "<<gamma<<" "<<k<<" "<<sum<<" "<<old<<" "<<nl<<" "<<add<<" "<<sp<<" "<<kin<<" "<<sq<<" "<<harmonic.real()<<" "<<harmonic.imag()<<" "<<source.real()<<" "<<source.imag()<<"\n";
   swap(x,b);
  }
  double sum=0,old=0;Z z=0;
  for(int i=0;i<N;i++){sum+=x[i];old+=b[i];z+=c[i]*x[i];}
  cout<<id<<" "<<gamma<<" "<<steps<<" "<<sum<<" "<<old<<" 0 0 0 0 0 "<<z.real()<<" "<<z.imag()<<" 0 0\n";
 }
};
int main(){
 cout<<setprecision(17);
 Box(10).verify();
 int id,n,steps,r,shift;double q,amp,width,phase,v,re,im;
 V cell(5);
 while(cin>>id>>n>>steps>>r>>q>>amp>>width>>phase>>shift>>v>>re>>im){
  for(auto& a:cell)cin>>a;
  Box box(n);
  for(double gamma:{-1.,0.,.001})box.run(id,steps,gamma,r,q,amp,width,phase,shift,v,re,im,cell);
 }
}
