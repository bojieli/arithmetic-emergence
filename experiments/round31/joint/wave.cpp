
#include <vector>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
using F=vector<C>;
void test(int m,int r,double v,int div,double amp,double kick=0){
    bool corrected=div<0;div=abs(div);double h=1./m,pi=acos(-1.),ga=1/sqrt(1-v*v),dt=h/div;
    const int n=72*m+1;
    double a=.1,om=sqrt(1+3*a+pow(2*m*m*sin(pi*r/(12*m*m)),2));
    double freq=sqrt(om*om-a*log(amp*amp)), q=h*ga*v*freq;
    F x(n),p(n),y(n),z(n),u(n),w(n),S(n),T(n);
    auto rhs=[&](const F& f,int i){
        return (f[i-1]+f[i+1]-2.*f[i])*(1./(h*h))-(om*om-a-a*log(max(1e-110,norm(f[i]))))*f[i];
    };
    double omLab=corrected?sqrt(om*om+4*sin(q/2)*sin(q/2)/(h*h)):freq*ga;
    double packetv=corrected?sin(q)/(h*omLab):v;
    for(int i=1;i<n-1;i++){
        double d=(i-n/2)*h+4*v;
        x[i]=amp*exp(C(-a*ga*ga*d*d/2,-q*d/h));
        p[i]=C(kick+a*ga*ga*packetv*d,omLab)*x[i];
    }
    auto energy=[&](){
        double e=0;
        for(int i=1;i<n;i++)e+=norm(p[i])+norm(x[i]-x[i-1])/(h*h)+(om*om-a*log(max(1e-110,norm(x[i]))))*norm(x[i]);
        return e;
    };
    double initial=energy(),phase=0,X0=0,prev=0,low=1,lowest=1,X=0,width=0;
    double mid=0,ph=0,rate=0,Q=0,step=0,narrow=0,pk=0;
    for(int j=0;j<=8*m*div;j++){
        if(j%(div/4)==0){
            C s=0;
            double M=0,M1=0,M2=0,intens=0;
            for(int i=1;i<n;i++){
                double l=(i-n/2)*h;
                double charge=imag(conj(x[i])*p[i]); M+=charge;M1+=l*charge;M2+=l*l*charge;
                s+=x[i]*conj(x[i-1]);intens+=norm(x[i]);
            }
            X=M1/M;
            width=sqrt(M2/M-X*X);
            double g=arg(s);low=min(low,abs(s)/intens);
            C A=0;
            for(int i=1;i<n;i++) A+=x[i]*abs(x[i])*polar(1.,-g*((i-n/2)-X/h));
            double t=arg(A);
            lowest=min(lowest,abs(A)/intens);
            if(j==0)X0=X;
            else phase+=remainder(t-prev,2*pi);
            prev=t;
            int o=n/2;
            if(j==4*m*div){
              ph=phase;mid=X;pk=abs(x[o]);Q=h*sqrt(a/pi)*M;
              step=arg(x[o-m/2]*conj(x[o+m/2]));narrow=m>2?2*arg(x[o-m/4]*conj(x[o+m/4])):step;
            }
            if(j==15*m*div/4)rate=arg(x[o]);
            if(j==17*m*div/4)rate=2*remainder(arg(x[o])-rate,2*pi);
        }
        if(j==8*m*div)break;
        y=x;z=p;
        for(int l=0;l<4;l++){
            const double b=(l==1||l==2)?2.:1.;
            for(int i=1;i<n-1;i++){
                C R=rhs(y,i);
                if(l==0){S[i]=z[i];T[i]=R;}
                else {S[i]+=b*z[i];T[i]+=b*R;}
                if(l<3){u[i]=x[i]+(l<2?.5:1.)*dt*z[i];w[i]=p[i]+(l<2?.5:1.)*dt*R;}
                else {x[i]+=dt/6*S[i];p[i]+=dt/6*T[i];}
            }
            swap(y,u);swap(z,w);
        }
    }
    cout<<m<<" "<<r<<" "<<v<<" "<<amp<<" "<<div<<" "<<pk<<" "<<rate<<" "<<step<<" "<<(X-mid)/4<<" "<<(phase-ph)/4<<" "<<energy()*h*sqrt(a/pi)/2<<" "<<Q<<" "<<narrow<<" "<<kick<<" "<<energy()/initial-1<<"\n";
}
int main(){
  cout<<setprecision(16);
  for(int m:{2,4,8,16})for(int r:{0,1,-2,3,5})for(double v:{-.6,.2,.8})for(double A:{.5,1.,1.5}){
    test(m,r,v,12,A);
    if(m==16) test(m,r,v,24,A);
  }

  for(double g:{-.15,.15})for(int r:{0,1,-2,3,5})for(double v:{-.6,.2,.8})for(double A:{.5,1.,1.5})test(16,r,v,12,A,g);
}
