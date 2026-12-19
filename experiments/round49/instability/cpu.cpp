#include <array>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
using C=complex<double>;
double force(double x){return x==0?0:x*(.1*log(x*x)-1.3);}
double osc(double t){
    int n=ceil(abs(t)*256)+1;
    double h=t/n,a=1,b=0;
    for(int i=0;i<n;i++){
        double k=force(a),l=force(a+h*b/2),m=force(a+h*(b+h*k/2)/2),p=force(a+h*(b+h*l/2));
        a+=h*(b+h*(k+l+m)/6);
        b+=h*(k+2*l+2*m+p)/6;
    }return a;
}
double V(double x){return x?.05*x*x*(1-2*log(abs(x))):0;}
double divided(double y,double z){
    if(y==-z)return 0.;
    if(y==z)return -.2*y*log(abs(y));
    double a=max(abs(y),abs(z)),r=min(abs(y),abs(z))/a;
    double t=(r-1)*(r+1);
    return .05*(y+z)*((r==0?1:t==0?0:1.-r*r*(r>.5?log1p(t):2*log(r))/t)-2*log(a));
}
int main(){
 const int m=10,n=242,N=5*m*m*n;
 const double dt=.1,B=2*acos(-1.)/5,a=.1,b=hypot(a,B/2),F=sqrt(1+2*b+a);
 vector<array<int,6>> adj(N);
 vector<double> u(N),p(N),f(N);
 vector<bool> inside(N);
 auto id=[&](int x,int y,int z,int w){return (((w+n)%n*m+(y+m)%m)*m+(x+m)%m)*5+(z+10)%5;};
 double before=osc(-dt);
 for(int x=0;x<m;x++)for(int y=0;y<m;y++)for(int k=0;k<n;k++)for(int z=0;z<5;z++){
   int l=id(x,y,z,k);
   adj[l]={id(x+1,y,z,k),id(x-1,y,z,k),id(x,y+1,z+x,k),id(x,y-1,z-x,k),id(x,y,z,k+1),id(x,y,z,k-1)};
   double X=remainder(x,m),Y=remainder(y,m),w=remainder(k,n)/2,R=X*X+Y*Y;
   inside[l]=R+w*w<=25;
   double G=exp(-.5*a*(R+w*w)),T=.01*exp(-.5*(b*R+a*w*w));
   u[l]=G+T*cos(B*z-.5*B*X*Y);
   p[l]=G*before+T*cos(B*z-F*dt-.5*B*X*Y);
 }
 cout<<setprecision(16);
 for(int t=0;t<=100;t++){
   double E=0,H=0,core=0,W=0,one=0,two=0;
   for(int i=0;i<N;i++){
     double K=u[i];
     for(int j=0;j<6;j++)K+=(j<4?1:4)*(u[i]-u[adj[i][j]]);
     double rhs=2*u[i]-p[i]-dt*dt*K;
     double q=rhs;
     for(int j=0;j<26;j++){
       double y=rhs-dt*dt*divided(q,p[i]);
       if(abs(y-q)<1e-16*(abs(q)+abs(y)+abs(p[i]))+1e-60){q=y;break;}
       q=y;
     }
     f[i]=q;
     if(t%10)continue;
     H+=pow((u[i]-p[i])/dt,2)+K*p[i]+V(u[i])+V(p[i]);
     E+=u[i]*K+pow((f[i]-p[i])/(2*dt),2)+2*V(u[i]);
   }
   if(t%10){p.swap(u);u.swap(f);continue;}
   for(int i=0;i<N;i+=5){
     C z=0,w=0,x=0,y=0;
     for(int j=0;j<5;j++){
       double vel=(f[i+j]-p[i+j])/(2*dt);
       z+=u[i+j]*polar(1.,B*j);w+=vel*polar(1.,B*j);
       x+=u[i+j]*polar(1.,2*B*j);y+=vel*polar(1.,2*B*j);
     }
     double v=.4*(norm(z)+norm(w)),d=.4*(norm(x)+norm(y));
     W+=v+d;if(inside[i])core+=v+d;one+=v;two+=d;
   }
   cout<<E/2<<" "<<core/W<<" "<<one/2<<" "<<two/2<<" "<<H/2<<"\n";
   p.swap(u);u.swap(f);
 }
}
