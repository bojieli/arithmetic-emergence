#include <cmath>
#include <iostream>
#include <complex>
#include <iomanip>
#include <vector>
#include <algorithm>
using namespace std;
using Z=complex<double>;
const double h=.2,k=.20890894205034952,peak=84.79318771573914;
int m,n,l;
int id(int x,int y,int w,int r){
 return (((w+n)%n*m+(y+m)%m)*m+(x+m)%m)*5+(r+5*m)%5;
}
double force(double x){return x*(.2*log(abs(x))-1);}
double V(double x){return x*x*(.55-.1*log(abs(x)));}
struct State{
 vector<double> z,p,v,w;
 State():z(l),p(l),v(l),w(l){}
 void step(){
  for(int i=0;i<l;i++){
   double a=force(z[i]);
   for(int j=0;j<12;j++)a+=(j<6?k:1)*(z[ne[i*12+j]]-z[i]);
   w[i]=2*z[i]-p[i]+h*h*a;
   v[i]=(w[i]-p[i])/(2*h);
  }
 }
 double energy(int i){
  double e=.5*v[i]*v[i]+V(z[i]);
  for(int j=0;j<12;j++)e+=.25*(j<6?k:1)*pow(z[ne[12*i+j]]-z[i],2);
  return e;
 }
 void mean(State&c){
  for(int i=0;i<l;i+=5){
   double a=0,b=0;
   for(int j=i;j<i+5;j++){a+=z[j]/5;b+=v[j]/5;}
   for(int j=i;j<i+5;j++){c.z[j]=a;c.v[j]=b;}
  }
 }
 void move(){p.swap(z);z.swap(w);}
 static vector<int> ne;
};
vector<int> State::ne;
int main(){
 int mode,steps;
 double q,amp,s,v,ar,ai,cell[5];
 cin>>m>>n>>mode>>steps>>q>>amp>>s>>v>>ar>>ai;
 for(auto& t:cell)cin>>t;
 l=m*m*n*5;
 State u,b,c;
 State::ne.resize(l*12);
 for(int i=0;i<l;i++){
  int x=i/5%m,y=i/(5*m)%m,w=i/(5*m*m),r=i%5,W=w>n/2?w-n:w;
  int count=0;
  for(int stride:{1,5})for(int d:{-stride,stride}){
   for(int a:{id(x+d,y,w,r),id(x,y+d,w,r+d*x),id(x,y,w+d,r)})State::ne[i*12+count++]=a;
  }
  b.p[i]=b.z[i]=((x+y+w)%2?-1:1)*peak;
  double d2=.04*(pow(min(x,m-x),2)+pow(min(y,m-y),2));
  Z z=polar(amp*cell[x%5],q*W+2*M_PI*mode*r/5);
  u.z[i]=b.z[i]+z.real()*exp(-.5*(d2+pow(h*W,2))/(s*s));
  u.p[i]=b.p[i]+(z*Z(ar,ai)).real()*exp(-.5*(d2+pow(h*W+h*v,2))/(s*s));
 }
 cout<<setprecision(17);
 for(int t=0;t<=steps;t++){
  u.step();b.step();
  if(t%8==0){
   u.mean(c);
   long double counter=0,excess=0,action=0,positive=0,rem=0;
   for(int i=0;i<l;i++){
    counter+=u.energy(i)-c.energy(i);
    excess+=u.energy(i)-b.energy(i);
    double f=.5*pow(u.v[i]-b.v[i],2),d=u.z[i]-b.z[i];
    for(int j=0;j<12;j++){
     int r=State::ne[i*12+j];
     f+=.25*(j<6?k:1)*pow((u.z[r]-b.z[r])-d,2);
    }
    positive+=f;
    rem+=f+V(u.z[i])-V(b.z[i])+d*force(b.z[i]);
    if(i%5==0){
     Z a=0,y=0;
     for(int j=0;j<5;j++){
      auto v=polar(.4,-2*M_PI*j*mode/5);
      a+=v*u.z[i+j];y+=v*u.p[i+j];
     }
     action+=(conj(a)*y).imag()/h;
    }
   }
   cout<<t<<" "<<positive*.008<<" "<<rem*.008<<" "<<excess*.008<<" "<<counter*.008<<" "<<action*.008<<"\n";
  }
  u.move();b.move();
 }
}
