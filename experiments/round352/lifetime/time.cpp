#include <algorithm>
#include <fstream>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <vector>
#include <string>
#include <cassert>
using namespace std;
using Z=complex<double>;using V=vector<double>;
constexpr double pi=3.14159265358979323846;
double fifth(double x){return x*x*x*x*x;}
using Vec=vector<double>;
struct Profile{
 double N,mu,K,E;Vec r,a,b;
 bool read(istream& f){
  int n;if(!(f>>N>>n>>mu>>K>>E))return false;
  r.resize(n);a.resize(n);b.resize(n);for(int j=0;j<n;j++){f>>r[j]>>a[j]>>b[j];assert(f&&r[j]>0&&(j==0||r[j]>r[j-1]));}return true;
 }
 double get(double x,const Vec&v)const{
  int i=upper_bound(r.begin(),r.end(),x)-r.begin()-1;
  assert(i+2<(int)r.size());if(i<1)return v.front();
  double z=log(x/r[i])/.005;
  return v[i-1]*(-z*(z-1)*(z-2)/6)+v[i]*((z+1)*(z-1)*(z-2)/2)-v[i+1]*((z+1)*z*(z-2)/2)+v[i+2]*((z+1)*z*(z-1)/6);
 }
};
int main(int argc,char**argv){
 string mode=argv[1];double N=atof(argv[2]),R=atof(argv[3]),h=atof(argv[4]),T=atof(argv[5]),ratio=atof(argv[6]);int bc=atoi(argv[7]);double delta=atof(argv[8]);
 double dt=ratio*h;int n=lround(R/h),steps=lround(T/dt),stride=lround(8/dt);
 assert(abs(stride*dt-8)<1e-8&&ratio<=1);
 double g=(mode.find("free")!=string::npos?0.:1.),beta=pow(N,6);
 bool first=mode.find("outer")==string::npos,second=mode.find("inner")==string::npos;
 double r1=78,r2=210,w1=96,w2=156;
 auto rr=[](double r,double w){return r*r+w*w*(1./12.-5./(8*pi*pi));};
 double s1=rr(r1,w1),s2=rr(r2,w2);
 double a=1./3200,b=a;
 if(mode.find("lag")!=string::npos){b=1./4800;a=sqrt(((s1+s2)*a*a-s2*b*b)/s1);}
 if(mode.find("rev")!=string::npos)b=-b;
 if(mode.find("still")!=string::npos)b=a=0;
 if(mode.find("blast")!=string::npos){a=b=1./800;}
 if(mode.find("fast")!=string::npos){a=b=1./1600;}
 double E0=(first?.5*(4*pi*pi/(3*w1*w1)+.25*a*a*s1):0)+(second?.5*(4*pi*pi/(3*w2*w2)+.25*b*b*s2):0);
 V v(n+1),old(n+1),next(n+1),ir(n+1);vector<Z> u(n+1),inv(n+1),upper(n+1),work(n+1);
 Z off(0,-dt/(2*h*h)),diag=1.-2.*off;
 for(int j=1;j<=n;j++){
  double r=j*h;ir[j]=1/r;
  if(first&&abs(r-r1)<w1/2)u[j]=polar(sqrt(4/(3*w1))*pow(cos(pi*(r-r1)/w1),2),-.25*a*r*r);
  if(second&&abs(r-r2)<w2/2)u[j]=polar(sqrt(4/(3*w2))*pow(cos(pi*(r-r2)/w2),2),delta-.25*b*r*r);
  inv[j]=1./(diag-off*upper[j-1]);upper[j]=off*inv[j];
 }
 auto source=[&](int j){return g*norm(u[j])*ir[j]-beta*v[j]*pow(v[j]*ir[j],4);};

 double mu=0;bool stat=mode=="stat"||mode=="breathe";
 if(stat){
  Profile p;ifstream inp("profiles.txt");assert(p.read(inp)&&p.N==N);
  mu=p.mu;double scale=mode=="stat"?1.:1.+delta,mass=0;
  for(int j=1;j<=n;j++){
    double r=h*j;
    u[j]=j<n?r*p.get(r/scale,p.a)*pow(scale,-1.5):0.;
    v[j]=r*p.get(r,p.b);mass+=h*norm(u[j]);
  }
  for(auto &z:u)z/=sqrt(mass);
 }
 for(int j=1;j<=n;j++)old[j]=v[j]+.5*dt*dt*(source(j)+(v[j-1]+v[j<n?j+1:j-1]-2*v[j])/(h*h));

 vector<int> det;for(double r:{100.,200.,400.,800.})det.push_back(lround(r/h));
 V Es(4),Em(4),M(4),ys(4),qm(4),ps(4),pm(4);
 cout<<setprecision(16);stride=lround(2/dt);
 for(int m=0;m<=steps;m++){
  for(int j=1;j<n;j++){
   double z=v[j]*ir[j];
   next[j]=2*v[j]-old[j]+ratio*ratio*(v[j-1]+v[j+1]-2*v[j])+dt*dt*(g*norm(u[j])*ir[j]-beta*v[j]*z*z*z*z);
  }
  next[n]=bc?2*v[n]-old[n]+2*ratio*ratio*(v[n-1]-v[n])-dt*dt*beta*fifth(v[n]*ir[n])*R:v[n-1]+(ratio-1)/(ratio+1)*(next[n-1]-v[n]);


 auto vel=[&](int j){return (next[j]-old[j])/(2*dt);};
 auto ud=[&](int j){return Z(0,1)*((u[j+1]+u[j-1]-2.*u[j])/(h*h)+(mu+v[j]*ir[j])*u[j]);};
 for(int k=0;k<4;k++){
  int j=det[k];
  double ss=-.5*(vel(j)+vel(j+1))*(v[j+1]-v[j])/h;
  double mm=-real(conj(ud(j)+ud(j+1))*(u[j+1]-u[j]))/h;
  double qq=2.*imag(conj(u[j])*u[j+1])/h;
  if(m){Es[k]+=.5*dt*(ps[k]+ss);Em[k]+=.5*dt*(pm[k]+mm);M[k]+=.5*dt*(qm[k]+qq);}
  ps[k]=ss;pm[k]=mm;qm[k]=qq;
 }
 if(m%stride==0){
  cout<<m*dt<<" "<<norm(u[1])/(h*h)<<" "<<v[1]/h;
  double K=0,A=0,E=0,core=0;int k=0;
  for(int j=1;j<=det[3];j++){
   double r=h*j,q=norm(u[j]),phi=v[j]*ir[j];
   auto edge=[&](int i){return norm(u[i]-u[i-1])+.5*pow(v[i]-v[i-1],2);};
   E+=.5*(edge(j)+edge(j+1))/h+h*(.5*pow(vel(j),2)+beta*pow(phi,6)*r*r/6-(mu+phi)*q);
   A+=h*q;if(r<=10)core+=h*q;
   if(j==det[k]){
    cout<<" "<<A<<" "<<E<<" "<<Es[k]<<" "<<Em[k]<<" "<<M[k]<<" "<<ps[k]<<" "<<pm[k]<<" "<<vel(j)<<" "<<(v[j+1]-v[j-1])/(2*h);
    ++k;
   }
  }
  cout<<" "<<core<<" "<<mu<<"\n";
 }
  if(m==steps)break;
  for(int j=1;j<n;j++){
   double a=.5*g*dt*v[j]*ir[j];
   u[j]*=Z(cos(a),sin(a));
   work[j]=(u[j]-off*work[j-1])*inv[j];
  }
  for(int j=n-1;j>=1;j--){
   work[j]-=upper[j]*work[j+1];
   double a=.5*g*dt*next[j]*ir[j];
   u[j]=(2.*work[j]-u[j])*Z(cos(a),sin(a));
  }
  v.swap(old);v.swap(next);
 }

}
