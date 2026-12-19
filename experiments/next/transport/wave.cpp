// C++17. Independent normalized parallel transport and RK4 integrations.
#include <algorithm>
#include <complex>
#include <iomanip>
#include <iostream>
#include <vector>
#include <cmath>
using namespace std;
using z=complex<double>;
const double pi=acos(-1.);
const z I(0.,1.);
struct Spin {
 z a,b;
 Spin operator+(Spin x)const{return {a+x.a,b+x.b};}
 Spin operator*(z c)const{return {a*c,b*c};}
};
z inner(Spin p,Spin v){return conj(p.a)*v.a+conj(p.b)*v.b;}
Spin unit(Spin p){return p*(1./sqrt(real(inner(p,p))));}
struct H {
 double h;z w; // diagonal and top-right element
 Spin operator()(Spin p)const{return {h*p.a+w*p.b,conj(w)*p.a-h*p.b};}
};
H hamiltonian(int design,z e,double u){
 double t=2*pi*u;
 if(design==0){
   double d=.6*cos(t),h=1.2*sin(t);
   z w=1.+d+(1.-d)*conj(e);
   double n=sqrt(h*h+norm(w));
   return {h/n,w/n};
 }
 return {cos(t),u<=.5?sin(t)*z(1):(-sin(t))*e};
}
Spin advance(int d,z e,Spin p,double T,int l,bool geom){
 double dt=T/l;
 H old=hamiltonian(d,e,0);
 for(int i=0;i<l;i++){
   H end=hamiltonian(d,e,(i+1.)/l);
   if(geom) p=unit(p+end(p)*(-1.));
   else{
     H mid=hamiltonian(d,e,(i+.5)/l);
     z s=-I*dt;
     Spin a=old(p)*s,b=mid(p+a*.5)*s,c=mid(p+b*.5)*s,f=end(p+c)*s;
     p=p+(a+b*2.+c*2.+f)*(1./6);
   }
   old=end;
 }
 return p;
}
void test(int d,double T,int L,int n){
 vector<Spin> p(n),initial(n);
 vector<z> W(n);
 for(int j=0;j<n;j++){
    z e=polar(1.,2*pi*j/n);
    p[j]=initial[j]=unit(Spin{0.,1.}+hamiltonian(d,e,0)({0.,1.})*(-1.));
    W[j]=inner(p[j],advance(d,e,p[j],T,L,true));
 }
 for(int c=1;c<=3;c++){
   z overlap=0.;double leak=0.,mass=0.,mean=0.,m2=0.,target=0.,spread=0.,err=0.;
   vector<double> slopes;
   for(int j=0;j<n;j++){
     z e=polar(1.,2*pi*j/n);
     p[j]=advance(d,e,p[j],T,L,T==0);
     z v=inner(initial[j],p[j]);
     overlap+=v*pow(e,c)/double(n);
     err=max(err,abs(inner(p[j],p[j])-1.));
     leak+=(real(inner(p[j],p[j]))-norm(v))/n;
     double ds=arg(conj(W[j])*W[(j+1)%n])*n/(2*pi)+1.;
     spread+=ds*ds/n;
   }
   for(int x=-n/2;x<n/2;x++){
     Spin amp{0.,0.};
     for(int j=0;j<n;j++)amp=amp+p[j]*(polar(1.,2*pi*j*x/n)/double(n));
     double r=real(inner(amp,amp)); mass+=r;mean+=x*r;m2+=x*x*r;
     if(x==c)target=r;
   }
   cout<<d<<','<<T<<','<<L<<','<<n<<','<<c<<','<<norm(overlap)<<','<<target<<','<<mean<<','<<sqrt(max(0.,m2-mean*mean))<<','<<leak<<','<<sqrt(spread)<<','<<err<<','<<mass<<'\n';
 }
}
int main(){
  cout<<setprecision(13)<<"design,T,L,n,cycles,translation_fidelity,target_prob,mean,sd,leak,rms_geometric_slope_error,norm_drift,mass\n";
  for(int d=0;d<=1;d++){
    for(int n:{128,256}){
      for(double T:{0.,80.,pi*sqrt(3.),pi*sqrt(3.)*1.05,pi*sqrt(15.),6.5}){
       test(d,T,n*32,n);
      }
    }
  }
}
