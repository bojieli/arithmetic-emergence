#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
struct V{
 double x,y;
 V operator+(V b)const{return {x+b.x,y+b.y};}
 V operator-(V b)const{return {x-b.x,y-b.y};}
 V operator*(double c)const{return {x*c,y*c};}
 double norm()const{return x*x+y*y;}
};
// Periodic displacements about an affine strain, with uniform drift integrated explicitly.
void test(int n,double s,double v,double beta,double eps,int pol){
 double h=160./n,dt=h/5;
 vector<V> u(n),p(n),f(n);
 V base{s,0},boost{v,0};
 auto stress=[&](V a){return a*(1+beta*a.norm());};
 auto force=[&](){
 for(int i=0;i<n;i++)f[i]=stress(base+(u[(i+1)%n]-u[i])*(1/h))-stress(base);
 };
 auto energy=[&](){
 double e=0;
 for(int i=0;i<n;i++){
 V d=(u[(i+1)%n]-u[i])*(1/h);
 double b=2*s*d.x+d.norm();
 e+=.5*(p[i]-boost).norm()+.5*(1+beta*s*s)*d.norm()+.25*beta*b*b;
 }
 return e*h;};
 for(int i=0;i<n;i++){p[i]=boost;double x=i*h-32; double z=eps*exp(-x*x/8);u[i]=pol?V{0,z}:V{z,0};}
 double init=energy(),drift=0;
 double m[2]={},w[2]={};
 force();
 for(int t=0;t<=round(58/dt);t++){
 for(int a=0;a<2;a++){
 int j=round((52+28*a)/h);
 double amp=(u[j]-boost*(t*dt)).norm();
 m[a]+=amp*t*dt;w[a]+=amp;
 }
 if(t%20==0)drift=max(drift,abs(energy()/init-1));
 auto kick=[&](){for(int i=0;i<n;i++)p[i]=p[i]+(f[i]-f[(i+n-1)%n])*(dt/(2*h));};
 kick();for(int i=0;i<n;i++)u[i]=u[i]+p[i]*dt;
 force();kick();
 }
 double c=28/(m[1]/w[1]-m[0]/w[0]);
 cout<<setprecision(12)<<n<<","<<s<<","<<v<<","<<beta<<","<<eps<<","<<pol<<","<<.5*(s*s+v*v)+.25*beta*pow(s,4)<<","<<c<<","<<sqrt(1+beta*s*s*(pol?1:3))<<","<<drift<<"\n";
}
int main(int argc,char** argv){
 int k=atoi(argv[1]);
 if(k==1)for(double s:{0.,.25,.5,.75})for(int a:{0,1})test(1600,s,0,1,.0001,a);
 if(k==2)for(int a:{0,1}){
 test(1600,0,sqrt(.28125),1,.0001,a);
 test(1600,.5,0,1,.0001,a);
 test(1600,sqrt(.28125),0,0,.0001,a);}
 if(k==3)for(int n:{400,800,1600,3200})for(double e:{.01,.001,.0001})for(int a:{0,1})test(n,.5,0,1,e,a);
}
