// Unprojected synthesis at one stroboscopic time on the finite torus.
#include <iostream>
#include <iomanip>
#include <complex>
#include <vector>
#include <array>
#include <cmath>
#include <algorithm>
#include <cassert>
using namespace std;
using Z=complex<double>;
using V=vector<Z>;
struct Pair {Z u,p;};
inline Pair add(Pair a,Pair b,Z c){return {a.u+c*b.u,a.p+c*b.p};}
struct Map {double a,b,c,d;};
Map mult(Map A,Map B){return {A.a*B.a+A.b*B.c,A.a*B.b+A.b*B.d,A.c*B.a+A.d*B.c,A.c*B.b+A.d*B.d};}
Map power(Map A,int n){
 Map z{1,0,0,1};
 while(n){if(n%2)z=mult(z,A);A=mult(A,A);n/=2;}
 return z;
}
constexpr double K0=.20890894205034952;
int main(){
 int d,L,M,steps,space;double k,gamma,amp,s,mu,alpha,c2,linear,nom,drift,origin,sx0,mx0;
 cin>>d>>L>>M>>k>>gamma>>steps>>space>>amp>>s>>mu>>alpha>>c2>>linear>>nom>>drift>>origin>>sx0>>mx0;
 const double pi=acos(-1.),chi=(sqrt(5.)-1)/4,chi2=(1+4*chi*chi)/5;
 int m=5*d*L,n=2*M+1,N=steps;assert(2*M<d*L);
 double e=1./d,h=.2*e,K=K0*e*e,H=1+K0-K,c=sqrt(c2),r=1+.04*(.2*log(84.79318771573914)-.8),u[4]={1.,r,r,1.};
 vector<double> q(n),disp(n);V X(n),A(n);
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
 int rad=20*d,R=2*rad+1;
 array<int,5> center;
 for(auto &j:center){double v;cin>>v;j=lround(v/h);}
 int start=*min_element(center.begin(),center.end())-rad,end=*max_element(center.begin(),center.end())+rad;
 V points((end-start+1)*n),axis(R*n);
 for(int a=0;a<n;a++){
   for(int i=0;i<R;i++)axis[i*n+a]=polar(1.,(i-rad)*h*q[a]);
   for(int z=start;z<=end;z++)points[(z-start)*n+a]=polar(1.,z*h*q[a]);
 }
 vector<Pair> slice(n*n*5),fy(n*R*n),row(n);
 double I=0,Q=0,P=0;
 for(int i=0;i<n;i++){
   fill(slice.begin(),slice.end(),Pair{});
   for(int j=0;j<n;j++)for(int b=0;b<5;b++){
     double root,wt;cin>>root>>wt;
     Z vec[5];for(auto &z:vec){double x,y;cin>>x>>y;z={x,y};}
     double lambda=disp[i]+disp[j]+K*(2*cos(h*q[i])+2*cos(h*q[j])-root);
     for(int a=0;a<n;a++){
        double kick=h*(lambda+disp[a])/(e*e);
        Map U{1,0,0,1};
        for(int s=0;s<4;s++){
          double x=kick*u[s]*u[s],y=h/(u[s]*u[(s+1)%4]);
          U=mult({1-x*y,y,-x,1},U);
        }
        double trace=.5*(U.a+U.d);
        Z ev=polar(1.,-acos(trace));
        Z initial=(ev-U.a)/U.b;
        U=power(U,N/4);
        for(int s=0;s<N%4;s++){
          double x=kick*u[s]*u[s],y=h/(u[s]*u[(s+1)%4]);
          U=mult({1-x*y,y,-x,1},U);
        }
        Z init=launch(i,j,a,acos(trace)),v0=initial*init;
        Pair Zf{U.a*init+U.b*v0,U.c*init+U.d*v0};
        Zf.p-=.5*kick*u[N%4]*u[N%4]*Zf.u;
        if(N%4==0)assert(abs(Zf.u-pow(ev,N/4)*init)<=1.e-10*abs(init));
        I+=chi2*wt*norm(Zf.u);Q-=chi2*wt*imag(conj(Zf.u)*Zf.p);P+=chi2*wt*norm(Zf.p);
        for(int t=0;t<5;t++){auto &z=slice[(j*5+t)*n+a];z=add(z,Zf,vec[t]);}
     }
   }
   for(int y=0;y<R;y++){
     int t=(y-rad+5*rad)%5;
     Pair *o=&fy[(y*n+i)*n];
     for(int j=0;j<n;j++){
       const Pair *l=&slice[(j*5+t)*n];
       for(int a=0;a<n;a++)o[a]=add(o[a],l[a],axis[y*n+j]);
     }
   }
 }
 assert(cin);
 array<array<double,4>,5> totals{};
 for(int y=0;y<R;y++)for(int x=0;x<R;x++){
   int dist=rad*rad-(x-rad)*(x-rad)-(y-rad)*(y-rad);if(dist<0)continue;
   int edge=int(sqrt(dist));
   fill(row.begin(),row.end(),Pair{});
   for(int i=0;i<n;i++){
     const Pair *o=&fy[(y*n+i)*n];
     for(int a=0;a<n;a++)row[a]=add(row[a],o[a],axis[x*n+i]);
   }
   for(int z=start+rad-edge;z<=end-rad+edge;z++){
     Pair out{};
     for(int a=0;a<n;a++)out=add(out,row[a],points[(z-start)*n+a]);
     double w=-imag(conj(out.u)*out.p);
     for(int id=0;id<5;id++)if(abs(z-center[id])<=edge){
       auto &v=totals[id];v[0]+=norm(out.u);v[1]+=w;v[2]+=norm(out.p);v[3]+=max(0.,-w);
     }
   }
 }
 cout<<setprecision(17)<<I<<" "<<Q<<" "<<P<<"\n";
 double volume=pow(double(m),3);
 for(int j=0;j<5;j++){
    auto t=totals[j];
    cout<<center[j]<<" "<<t[0]/(I*volume)<<" "<<t[1]/(Q*volume)<<" "<<t[2]/(P*volume)<<" "<<t[3]/(Q*volume)<<"\n";
 }
}
