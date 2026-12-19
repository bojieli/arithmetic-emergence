// Independent CPU solution using the five magnetic eigenvectors and canonical drift/kick variables.
#include <cmath>
#include <iostream>
#include <iomanip>
#include <complex>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;using Z=complex<double>;
constexpr double K0=.20890894205034952;
int main(){
  int d,L,M,steps,space;double k,gamma,amp,s,mu,alpha,c2,linear,nom,drift,origin,sx0,mx0;
  cin>>d>>L>>M>>k>>gamma>>steps>>space>>amp>>s>>mu>>alpha>>c2>>linear>>nom>>drift>>origin>>sx0>>mx0;
  int m=5*d*L,n=2*M+1,T=steps/space+1;assert(steps%space==0);
  double e=1./d,h=.2*e,K=K0*e*e,H=1+K0-K,c=sqrt(c2),r=1+.04*(.2*log(84.79318771573914)-.8),u[4]={1.,r,r,1.};
  const double pi=acos(-1.),chi=(sqrt(5.)-1)/4,chi2=(1+4*chi*chi)/5;
  vector<double> q(n),disp(n);
  vector<Z> X(n),A(n);
  double n0=0,n1=0;
  for(int i=0;i<n;i++){
    q[i]=2*pi*(i-M)/L;
    double a=q[i],b=a*h;
    disp[i]=4*K*pow(sin(b/2),2)+4*H*pow(sin(2.5*b),2);
    X[i]=polar(exp(-.25*pow(a/sx0,2)),30*hypot(mx0,c*a));
    A[i]=polar(exp(-.25*pow((a-k)/s,2)),30*hypot(mu,c*a)+linear*a);
    n0+=abs(X[i]);n1+=abs(A[i]);
  }
  for(int i=0;i<n;i++){X[i]/=n0;A[i]*=amp/n1;}
 vector<Z> radial(M*M+1);
 for(auto& val:radial){double x,y;cin>>x>>y;val=Z(x,y);}
 auto launch=[&](int i,int j,int a,double theta){int x=i-M,y=j-M,z=a-M,r=x*x+y*y+z*z;double beta=pow((1+1/(1+.04*(.2*log(84.79318771573914)-.8)))/2,2);
    double g0=1+.04*(.2*log(84.79318771573914)-.8);
    double om=sqrt(beta*(1+g0*g0)/2*K0*(5-sqrt(5.))/2+c2*4*pi*pi*r/(L*L));
    return r>M*M?Z{}:radial[r]*polar(1.,34.35*(theta/(4*h)-om));};
  vector<Z> line(T*n),muI(T),muQ(T),muP(T),tileU(T*n),tileP(T*n);
  vector<double>I(T),Q(T),pwr(T),Qt(T);
  // For fixed x,y and band, cross adjacent axial momenta without any spatial interpolation.
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){
    fill(tileU.begin(),tileU.end(),Z{}); fill(tileP.begin(),tileP.end(),Z{});
    for(int b=0;b<5;b++){
    double root,re,im,weight;
    if(!(cin>>root>>re>>im>>weight))return 2;
    double lambda=disp[i]+disp[j]+K*(2*cos(h*q[i])+2*cos(h*q[j])-root);
    Z coef=Z(re,im);
    double raw=weight*chi2;
    vector<Z> lastU(T),lastP(T);
    for(int a=0;a<n;a++){
      double l=lambda+disp[a],t=.5*h*l/(e*e);
      double a1=1.,b1=0.,c1=0.,d1=1.;
      for(int n=0;n<4;n++){
         double kick=2*t*u[n]*u[n],move=h/(u[n]*u[(n+1)%4]);
         c1-=kick*a1;d1-=kick*b1;
         a1+=move*c1;b1+=move*d1;
      }
      double cos0=.5*(a1+d1);assert(abs(cos0)<1&&b1>0);
      Z eig(cos0,-sqrt(1-cos0*cos0)),rho=(eig-a1)/b1;
      Z f=launch(i,j,a,acos(cos0)),v=f*rho;
      int next=0;
      for(int it=0;it<=steps;it++){
        if(it%space==0){
          int idx=next++;
          Z p=v-t*(u[it%4]*u[it%4])*f;
          line[idx*n+a]+=coef*f;tileU[idx*n+a]+=coef*f;tileP[idx*n+a]+=coef*p;
          I[idx]+=raw*norm(f);Q[idx]+=-raw*imag(conj(f)*p);pwr[idx]+=raw*norm(p);
          muI[idx]+=raw*conj(f)*lastU[idx];
          muQ[idx]+=raw*Z(0.,.5)*(conj(f)*lastP[idx]-conj(p)*lastU[idx]);
          lastU[idx]=f;lastP[idx]=p;
        }
        int b=it%4;
        v-=2*t*u[b]*u[b]*f;
        f+=(h/(u[b]*u[(b+1)%4]))*v;
      }
    }
  }
   for(int j=0;j<T;j++)for(int a=0;a<n;a++){
     int i=j*n+a;
     Qt[j]-=chi2*imag(conj(tileU[i])*tileP[i]);
     if(a)muP[j]+=Z(0.,chi2*.5)*(conj(tileU[i])*tileP[i-1]-conj(tileP[i])*tileU[i-1]);
   }
  }
  cout<<setprecision(17);
  for(int j=0;j<T;j++){
    int tick=j*space;double time=h*tick,xc=arg(muQ[j])*L/(2*pi),xi=arg(muI[j])*L/(2*pi),xp=arg(muP[j])*L/(2*pi);
    cout<<tick<<" "<<I[j]<<" "<<Q[j]<<" "<<pwr[j]<<" "<<xc<<" "<<xi<<" "<<abs(muQ[j])/Q[j]<<" "<<abs(muI[j])/I[j];
    int idx=0;
    for(double x:{nom*(time-30),origin+drift*time,xc,xi,0.,xp}){
      if(idx++==5)cout<<" "<<xp<<" "<<abs(muP[j])/Qt[j];
      double a=floor(x/h),b=x/h-a;Z y{};
      for(int i=0;i<n;i++)y+=line[j*n+i]*polar(1.,q[i]*h*a)*((1-b)+polar(b,q[i]*h));
      cout<<" "<<y.real()<<" "<<y.imag();
    }
    cout<<" "<<Qt[j]<<"\n";
  }
}
