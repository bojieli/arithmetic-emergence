#include <vector>
#include <cmath>
#include <complex>
#include <fstream>
#include <iostream>
#include <iomanip>
using namespace std;
using Z=complex<double>;
int main(int argc,char** argv){
 const int n=400;
 vector<Z> V(n*n),v(n),old(n),y(n),U(n),P(n);
 vector<double> D(n),W(n);
 ifstream f(argv[1],ios::binary);
 f.read((char*)V.data(),2*sizeof(double)*n*n);
 double B=2*acos(-1.)/5,a=.1,F=sqrt(1+2*hypot(a,B/2)+a);
 for(double& x:D)cin>>x;
 for(double& x:W)cin>>x;
 int s,d,L,kind;
 double q,q0,mu,K;
 cout<<setprecision(16);
 while(cin>>s>>d>>L>>kind>>q>>q0>>mu>>K){
   double dt=1./d;
   for(int i=0;i<n;i++){v[i]=sqrt(W[i]);old[i]=polar(sqrt(W[i]),-F*dt);}
   for(int j=0;j<=1200*d;j++){
      double delta=a*log(q*q);
      double next=2*q-q0+dt*dt*(delta-K)*q;
      for(int i=0;i<n;i++)y[i]=2.*v[i]-old[i]+dt*dt*(delta+2*a-1-mu-D[i])*v[i];
      if(j%(120*d)==0){
        double normtot=0,A;
        cin>>A;
        for(int i=0;i<n;i++){double u,w,p,x,total;cin>>u>>w>>p>>x>>total;normtot+=total;U[i]=Z(u,w);P[i]=Z(p,x);}
        cout<<s<<" "<<d<<" "<<L<<" "<<kind<<" "<<j/d<<" "<<q<<" "<<A<<" "<<normtot;
        for(int mode=0;mode<n;mode++){
           Z u=0,p=0;
           for(int i=0;i<n;i++){
             Z z=conj(V[mode*n+i]);
             u+=z*U[i];p+=z*P[i];
           }
           cout<<" "<<(norm(u)+norm(p))<<" "<<(norm(v[mode])+norm((y[mode]-old[mode])/(2*dt)));
        }
        cout<<"\n";
      }
      q0=q;q=next;old.swap(v);v.swap(y);
   }
 }
}
