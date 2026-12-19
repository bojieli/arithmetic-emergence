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

 bool stat=mode=="stat"||mode=="breathe";
 if(stat){
  Profile p;ifstream inp("profiles.txt");assert(p.read(inp)&&N==1);
  double scale=mode=="stat"?1.:1.1,mass=0;
  for(int j=1;j<=n;j++){
    double r=h*j;
    u[j]=j<n?r*p.get(r/scale,p.a)*pow(scale,-1.5):0.;
    v[j]=r*p.get(r,p.b);mass+=h*norm(u[j]);
  }
  for(auto &z:u)z/=sqrt(mass);
 }
 for(int j=1;j<=n;j++)old[j]=v[j]+.5*dt*dt*(source(j)+(v[j-1]+v[j<n?j+1:j-1]-2*v[j])/(h*h));
 int d=lround(atof(argv[9])/h),start=lround(atof(argv[10])/dt),end=lround(atof(argv[11])/dt);
 assert(d<n&&ratio==.5&&steps>=end+2*d);
 V A(end+1),B(end+1),meas(end+1),deriv(end+1),init(end+1),scalar(end+1);
 if(stat)for(int i=start;i<=end;i++){
   double x=i*dt;int j=floor(x/h);
   if(j+2<n&&j>1)init[i]=-.5*((v[j+1]-v[j-1])*(1-(x/h-j))+(v[j+2]-v[j])*(x/h-j))/(2*h);
 }
 V kk={0.,1e-6,2e-6,4e-6,8e-6,16e-6,32e-6,64e-6,.000128,.000256,.000512,.001024,.002048,.004096,.008192,.016384,.032768,.065536,.131072};
 vector<V> sinc(kk.size(),V(n+1));
 for(int j=1;j<=n;j++)for(int l=0;l<kk.size();l++){
   double x=j*h*kk[l];sinc[l][j]=x==0?1.:sin(x)/x;
 }
 cout<<setprecision(16);
 for(int m=0;m<=steps;m++){
  for(int j=1;j<n;j++){
   double z=v[j]*ir[j];
   next[j]=2*v[j]-old[j]+ratio*ratio*(v[j-1]+v[j+1]-2*v[j])+dt*dt*(g*norm(u[j])*ir[j]-beta*v[j]*z*z*z*z);
  }
  next[n]=bc?2*v[n]-old[n]+2*ratio*ratio*(v[n-1]-v[n])-dt*dt*beta*fifth(v[n]*ir[n])*R:v[n-1]+(ratio-1)/(ratio+1)*(next[n-1]-v[n]);

  int i=m-2*d;
  if(i>=start&&i<=end)meas[i]=.25*((next[d]-old[d])/dt-(v[d+1]-v[d-1])/h);
  for(int j=max(1,(m-end+1)/2);j<=min(d,(m-start)/2)&&m>=start;j++){
   int l=m-2*j;double w=(j==d?.25:.5)*h*ir[j];
   A[l]+=w*norm(u[j]);B[l]-=w*beta*fifth(v[j])*ir[j]*ir[j]*ir[j];
  }
  for(int j=max(1,(start-m+1)/2);j<=min(n,(end-m)/2)&&m<=end;j++){
   int l=m+2*j;double w=(j==n?.25:.5)*h*ir[j];
   A[l]-=w*norm(u[j]);B[l]+=w*beta*fifth(v[j])*ir[j]*ir[j]*ir[j];
  }
  if(m>=start&&m<=end){
    V q(kk.size()),f(kk.size());double fv=0,fd=0;
    for(int j=1;j<=n;j++){
      double y=h*(j==n?.5:1.)*beta*pow(v[j]*ir[j],3)*v[j],z=-y*v[j];
      fv+=z;fd-=5*y*(next[j]-old[j])/(2*dt);
      if((m-start)%stride==0){
        double x=h*norm(u[j]);
        for(int l=0;l<kk.size();l++){q[l]+=x*sinc[l][j];f[l]+=z*sinc[l][j];}
      }
    }
    deriv[m]=fd;scalar[m]=fv;
    if((m-start)%stride==0){
      cout<<"S "<<m*dt;for(int l=0;l<kk.size();l++)cout<<" "<<q[l]<<" "<<f[l];cout<<"\n";
    }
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

 for(int i=start;i<=end;i++)cout<<"A "<<i*dt<<" "<<A[i]<<" "<<B[i]<<" "<<meas[i]<<" "<<deriv[i]<<" "<<init[i]<<" "<<scalar[i]<<"\n";
}
