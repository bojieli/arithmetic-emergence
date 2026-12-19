#include <iostream>
#include <vector>
#include <algorithm>
#include <complex>
#include <cmath>
#include <array>
#include <iomanip>
#include <cassert>
using namespace std;
using Z=complex<double>;
using Cell=array<Z,25>;
using Vec=array<double,3>;
const double pi=acos(-1.),tau=2*pi,K0=.20890894205034952,A=84.79318771573914,B=35.209983648649875;
double freq(double lam,double h){
 double X=2+.04*(-.8+.2*log(A)-lam),Y=2+.04*(-.8+.2*log(B)-lam);
 double f=.5*((X*Y-2)*(X*Y-2)-(X-Y)*(X-Y))-1;
 return acos(min(1.,f))/(4*h);
}
struct Mode{Cell u;double w,err,lam;};
struct System{
 int m,r,n;double h,k,J;
 System(int M,int R):m(M),r(R),n(r%5?25:5),h(.2/m),k(K0/(m*m)),J(1+K0-k){}
 // Retain the exact stride-five phases. For period five its contribution is scalar.
 Mode state(Vec p){
    double x=h*p[0],y=h*p[1],z=h*p[2];
    double a=n==5?1.:k,b=n==5?0.:J;
    Z dx=polar(a,x),Dx=polar(b,5*x);
    double scalar=n==5?4*J*(pow(sin(2.5*x),2)+pow(sin(2.5*y),2)):0;
    double diag[25];
    for(int i=0;i<n;i++){
        double c=y+tau*r*i/25;
        diag[i]=a*(2+2*cos(c))+b*(2+2*cos(5*c));
    }
    Cell u={},v={};for(int i=0;i<n;i++)u[i]=1./sqrt(n);
    double e=0,res=0;
    for(int l=0;l<1500;l++){
        double norm2=0;e=0;
        for(int i=0;i<n;i++){
            v[i]=diag[i]*u[i]+dx*u[(i+1)%n]+conj(dx)*u[(i+n-1)%n]+Dx*u[(i+5)%n]+conj(Dx)*u[(i+n-5)%n];
            norm2+=norm(v[i]);e+=real(conj(u[i])*v[i]);
        }
        res=0;
        for(int i=0;i<n;i++)res+=norm(v[i]-e*u[i]);
        if(res<1.e-25)break;
        double h=1/sqrt(norm2);for(int i=0;i<n;i++)u[i]=v[i]*h;
    }
    assert(res<1e-20);
    // Positive quadratic form avoids subtracting two large numbers near the soft mode.
    double lam=4*k*pow(sin(.5*z),2)+4*J*pow(sin(2.5*z),2)+scalar;
    for(int j:{1,5}){
        if(n==5&&j==5)continue;
        double t=j==1?k:J;Z d=polar(1.,j*x);
        for(int i=0;i<n;i++){
            double c=y+tau*r*i/25;
            lam+=t*(norm(u[i]-d*u[(i+j)%n])+4*norm(u[i])*pow(sin(.5*j*c),2));
        }
    }
    double X=2+.04*(-.8+.2*log(A)-lam),Y=2+.04*(-.8+.2*log(B)-lam);
    double f=.5*((X*Y-2)*(X*Y-2)-(X-Y)*(X-Y))-1;
    return {u,acos(min(1.,f))/(4*h),sqrt(res),lam};
 }
};
double c0(int m){
 double k=K0/(m*m),J=1+K0-k;
 double x=2+.04*(-.8+.2*log(A)),y=2+.04*(-.8+.2*log(B));
 return sqrt(2*.04*(x+y)*(x*y-2)*.04*(k+25*J)/.64);
}
const double gamma0=.001, eta=1+.04*(-.8+.2*log(A));
const Z I(0,1);
double G(int j){return 2*((j==0||j==3)?1.:eta)/(1+eta);}
struct Tone{
 double l,w,Q;
 Z f[4];
 Tone(double lam,double h):l(lam),w(freq(l,h)){
    double a=1,b=0,c=0,d=1;
    double X=2+.04*(-.8+.2*log(A)-l),Y=2+.04*(-.8+.2*log(B)-l);
    for(double t:{X,Y,Y,X}){
        double v=t*a-c,z=t*b-d;c=a;d=b;a=v;b=z;
    }
    Z p=(polar(1.,-4*h*w)-a)/b;
    Q=imag(p);assert(Q>0);
    f[0]=1.;f[1]=X-p;f[2]=Y*f[1]-1.;f[3]=Y*f[2]-f[1];
 }
 double shift(double h){
    double s=0;for(int j=0;j<4;j++)s+=G(j)*norm(f[j]);
    return -.04*l*s/(Q*4*h);
 }
};
struct Wave {Tone t;Cell u;int x,y,z;double p;Z initial;Z delta[4]={};};
struct Kernel{Cell a={},b={};};
int main(){
 int m,r,N,cut,corr;
 double reg;
 cout<<setprecision(16);
 while(cin>>m>>r>>N>>cut>>corr>>reg){
  System S(m,r);int n=S.n;
  double h=S.h,D=S.k+25*S.J,C=12*(S.k+S.J),mu=reg*sqrt(D)/N,L=N*h,dp=tau/L,T=L/5,width=L/8,x0=.35*L;
  int cycles=round(T/(4*h));assert(cycles%4==0);
  auto ls=[&](double q){return 4*S.k*pow(sin(q/2),2)+4*S.J*pow(sin(2.5*q),2);};
  auto block=[](double q){return pow((1+2*cos(q)+2*cos(2*q))/5,2);};
  auto green=[&](double x,double y,double z){
      double l=ls(x)+ls(y)+ls(z),t=1-l/C;
      if(corr==2 && l==0)return 0.;
      return t*t*block(x)*block(y)*block(z)*m/((l+mu*mu*t*t)*double(N)*N*N);
  };
  double base=S.state({0,0,0}).lam;
  auto tone=[&](double p){return Tone(base+ls(p*h),h);};
  double step=.0001;
  auto speed=[&](double p){return (tone(p+step).w-tone(p-step).w)/(2*step);};
  double lo=-2.,hi=0;
  for(int i=0;i<42;i++){
    double p=(lo+hi)/2;
    if(speed(p)<-.68*c0(m))lo=p;else hi=p;
  }
  double p0=(lo+hi)/2,vel=speed(p0),H=tone(p0).shift(h);
  double dh=.002;
  double Hp=(tone(p0+dh).shift(h)-tone(p0-dh).shift(h))/(2*dh);
  double curv=(tone(p0+dh).w+tone(p0-dh).w-2*tone(p0).w)/(dh*dh);
  int k0=round(p0/dp),sz=2*cut+3;
  vector<Wave> modes;
  double total=0;
  for(int x=-cut;x<=cut;x++)for(int y=-cut;y<=cut;y++){
    Mode a=S.state({x*dp,y*dp,0});
    for(int z=-cut-1;z<=cut+1;z++){
      double p=dp*(k0+z);
      double f=abs(z)>cut?0.:exp(-.5*width*width*(dp*dp*(x*x+y*y)+pow(p-p0,2)));
      modes.push_back(Wave{Tone(a.lam+ls(p*h),h),a.u,x,y,z,p,polar(f,-p*x0)});
      total+=f*f;
    }
  }
  int bound=2*cut+1,bins=2*bound+1;
  auto index=[&](int x,int y,int z){return ((x+bound)*bins+y+bound)*bins+z+bound;};
  vector<Kernel> kernel(bins*bins*bins);
  Z unit[25][25];
  for(int a=0;a<n;a++)for(int i=0;i<n;i++)unit[a][i]=polar(1.,tau*a*i/n);
  for(int x=-bound;x<=bound;x++)for(int y=-bound;y<=bound;y++)for(int z=-bound;z<=bound;z++){
     Kernel &ker=kernel[index(x,y,z)];
     for(int a=0;a<n;a++){
         double X=tau*(x/double(N)+a/double(n)),Y=tau*y/N,W=tau*z/N;
         double v=green(X,Y,W),l=ls(X)+ls(Y)+ls(W);
         for(int i=0;i<n;i++){ker.a[i]+=v*unit[a][i];ker.b[i]+=v*l*unit[a][i];}
     }
  }
  for(auto &a:modes)for(auto &b:modes)if(norm(b.initial)>0){
    auto &ker=kernel[index(a.x-b.x,a.y-b.y,a.z-b.z)];
    Z spatial=0,temp=0;
    for(int i=0;i<n;i++)spatial+=conj(a.u[i])*b.u[i]*((a.t.l+b.t.l)*ker.a[i]-double(corr!=0)*ker.b[i]);
    for(int j=0;j<4;j++)temp+=G(j)*conj(a.t.f[j])*b.t.f[j];
    Z coeff=I*(.04*gamma0*.5/sqrt(a.t.Q*b.t.Q))*spatial*temp*b.initial;
    double angle=(a.t.w-b.t.w)*4*h;
    int cnt=cycles/4;
    Z block=abs(angle)<1e-14?Z(cnt):polar(1.,.5*(cnt-1)*angle)*(sin(cnt*angle/2)/sin(angle/2));
    Z turn=polar(1.,angle*cnt);
    for(int k=0;k<4;k++){
       a.delta[k]+=coeff*block;
       block=turn*block+(abs(angle)<1e-14?Z(cnt):polar(1.,.5*(cnt-1)*angle)*(sin(cnt*angle/2)/sin(angle/2)));
    }
  }
  double profile[21]={};
  for(int x=-10;x<=10;x++)for(int y=-10;y<=10;y++)for(int z=-10;z<=10;z++){
      profile[z+10]+=green(x*tau/N,y*tau/N,z*tau/N)*exp(-.25*width*width*dp*dp*(x*x+y*y+z*z));
  }
  for(int j=0;j<4;j++){
    double t=T*(j+1)/4,phase=0,imp=0,norm_error=0;
    Z M=0,dM=0;
    for(int i=0;i<(int)modes.size();i++){
       auto &a=modes[i];
       Z v=conj(a.initial)*a.delta[j];
       phase-=imag(v);imp+=2*a.p*real(v);norm_error+=2*real(v);
       if((i+1)%sz){
          auto &b=modes[i+1];
          Z turn=polar(1.,(b.t.w-a.t.w)*t);
          M+=a.initial*conj(b.initial)*turn;
          dM+=(a.delta[j]*conj(b.initial)+a.initial*conj(b.delta[j]))*turn;
       }
    }
    double area=0,force=0,acc=0;
    for(int i=0;i<1024;i++){
       double u=t*(i+.5)/1024,x=x0+vel*u,v=0,w=0;
       for(int k=-10;k<=10;k++){
          v+=profile[k+10]*cos(dp*k*x);w-=dp*k*profile[k+10]*sin(dp*k*x);
       }
       area+=v*t/1024;force+=w*t/1024;acc+=w*(t-u)*t/1024;
    }
    cout<<t<<" "<<phase/total<<" "<<imp/total<<" "<<imag(dM/M)/dp<<" "<<gamma0*H*area<<" "<<-gamma0*H*force<<" "<<gamma0*(Hp*area-curv*H*acc)<<" "<<norm_error/total<<" "<<arg(M)/dp<<" "<<x0+vel*t<<" "<<green(0,0,0)<<" "<<gamma0*H*t*green(0,0,0)<<" "<<H<<" "<<vel<<"\n";
  }
 }
}
