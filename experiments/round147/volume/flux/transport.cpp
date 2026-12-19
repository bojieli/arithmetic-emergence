// Sum the exact kick-current quadratic forms over each complete sampling interval.
#include <cmath>
#include <iostream>
#include <iomanip>
#include <complex>
#include <vector>
#include <cassert>
using namespace std;using Z=complex<double>;
constexpr double K0=.20890894205034952,pi=3.14159265358979323846;
struct Map{double a,b,c,d,g,h,i;};
int main(){
 int d,L,M,steps,space;double k,gamma,amp,s,mu,alpha,c2,linear,nom,drift,origin,sx0,mx0;
 cin>>d>>L>>M>>k>>gamma>>steps>>space>>amp>>s>>mu>>alpha>>c2>>linear>>nom>>drift>>origin>>sx0>>mx0;
 int n=2*M+1,T=steps/space+1;assert(space%4==0&&steps%space==0);
 double e=1./d,h=.2*e,K=K0*e*e,H=1+K0-K,c=sqrt(c2),r=1+.04*(.2*log(84.79318771573914)-.8),u[4]={1.,r,r,1.};
 const double chi=(sqrt(5.)-1)/4,chi2=(1+4*chi*chi)/5;
 vector<double> q(n),disp(n),vel(n),partial(T);
 vector<Z> X(n),A(n),line(n*T),circ(T);
 double n0=0,n1=0,Q=0;
 for(int i=0;i<n;i++){
    q[i]=2*pi*(i-M)/L;double a=q[i],b=a*h;
    disp[i]=4*K*pow(sin(b/2),2)+4*H*pow(sin(2.5*b),2);
    vel[i]=(K*sin(b)+5*H*sin(5*b))*h/(e*e);
    X[i]=polar(exp(-.25*pow(a/sx0,2)),30*hypot(mx0,c*a));
    A[i]=polar(exp(-.25*pow((a-k)/s,2)),30*hypot(mu,c*a)+linear*a);
    n0+=abs(X[i]);n1+=abs(A[i]);
 }
 for(int i=0;i<n;i++){X[i]/=n0;A[i]*=amp/n1;}
 vector<Map> maps(n);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int b=0;b<5;b++){
   double root,re,im,wt;cin>>root>>re>>im>>wt;
   double lambda=disp[i]+disp[j]+K*(2*cos(h*q[i])+2*cos(h*q[j])-root);
   Z coef=X[i]*X[j]*Z(re,im);
   double raw=norm(X[i]*X[j])*wt*chi2;
   vector<Z> lastU(T),lastP(T);
   for(int a=0;a<n;a++){
     double z=h*(lambda+disp[a])/(e*e);
     auto &v=maps[a];
     if(a<=M){
       v=Map{1,0,.5*z,1,0,0,0};
       for(int it=0;it<=space;it++){
          double g=u[it%4]*u[it%4],w=h*g*(it==0||it==space?.5:1.);
          v.g+=w*v.a*v.a;v.h+=2*w*v.a*v.b;v.i+=w*v.b*v.b;
          if(it==space)break;
          v.c-=z*g*v.a;v.d-=z*g*v.b;
          double f=h/(u[it%4]*u[(it+1)%4]);
          v.a+=f*v.c;v.b+=f*v.d;
       }
       v.c-=.5*z*v.a;v.d-=.5*z*v.b;
     }else v=maps[n-1-a];
     Z f=A[a],p=Z(0,-alpha)*f;
     Q+=alpha*raw*norm(f);
     for(int t=0;t<T;t++){
       line[t*n+a]+=coef*f;
       circ[t]+=raw*Z(0,.5)*(conj(f)*lastP[t]-conj(p)*lastU[t]);
       lastU[t]=f;lastP[t]=p;
       partial[t]+=raw*vel[a]*(v.g*norm(f)+v.h*real(conj(f)*p)+v.i*norm(p));
       Z next=v.a*f+v.b*p;p=v.c*f+v.d*p;f=next;
     }
   }
 }
 assert(cin);
 cout<<setprecision(17);
 double x=origin;
 for(int t=0;t<T;t++){
   double time=t*h*space;
   cout<<t*h*space<<" "<<abs(circ[t])/Q;
   for(double pos:{arg(circ[t])*L/(2*pi),origin+time*drift,x}){
     double j=floor(pos/h),frac=pos/h-j;Z y{};
     for(int i=0;i<n;i++)y+=line[t*n+i]*polar(1.,q[i]*h*j)*((1-frac)+polar(frac,q[i]*h));
     cout<<" "<<pos<<" "<<real(y)<<" "<<imag(y);
   }
   cout<<"\n";
   x+=partial[t]/Q;
 }
}
