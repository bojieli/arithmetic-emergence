#include "common.hpp"
#include <array>
#include <cassert>
struct Cell {Z u,p;};
struct Band {Z u,p;double a,b,c,d;};
int main(int argc,char**argv){
 M=atoi(argv[1]);L=atoi(argv[2]);N=2*M+1;int num=atoi(argv[5]);
 const int T=321;
 const double s=atof(argv[3]),mu=atof(argv[4]),alpha=.90;
 using Row=array<Z,145>;
 array<Row,6> A;
 Row X;
 for(int i=0;i<N;i++){
  double z=q(i),phase=30*hypot(mu,c*z);
  X[i]=polar(exp(-.25*sq(z/atof(argv[6]))),30*hypot(atof(argv[7]),c*z));
  for(int a=0;a<num;a++){
   double wave=a?(a+1)*.05:0,vel=c2*wave/hypot(mass,c*wave);
   double linear=30*(vel-c2*wave/hypot(mu,c*wave));
   A[a][i]=polar(exp(-.25*sq((z-wave)/s)),phase+linear*z);
  }
 }
 vector<Z> S(N*T),Q(N*T),J(N*T);
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){
  array<array<Band,5>,145> bands;
  for(int bt=0;bt<5;bt++){
   double t,re,im,wt;if(!(cin>>t>>re>>im>>wt))abort();
   double x=dt*q(i),y=dt*q(j);
   double l=disp(x)+disp(y)+k*(2*cos(x)+2*cos(y)-t);
   for(int z=0;z<N;z++){
    double L=l+disp(q(z)*dt);
    double a=1,b=0,h=0,d=1;
    for(int f=0;f<4;f++){
     double y=dt*sq(g[f])*L/sq(e),w=dt/(g[f]*g[(f+1)%4]);
     h-=y*a;d-=y*b;a+=w*h;b+=w*d;
    }
    Z U=X[i]*X[j]*Z(re,im);
    double m=.5*dt*L/sq(e);
    bands[z][bt]={U,-I*alpha*U,a+m*b,b,h+m*(d-a)-m*m*b,d-m*b};
   }
  }
  for(int n=0;n<T;n++){
   Z prevU{},prevP{};
   for(int z=0;z<N;z++){
    Z u{},p{};
    for(auto &b:bands[z]){
     u+=b.u;p+=b.p;
     Z t=b.a*b.u+b.b*b.p;b.p=b.c*b.u+b.d*b.p;b.u=t;
    }
    S[n*N+z]+=u;
    Q[n*N+z]+=-imag(conj(u)*p);
    J[n*N+z]+=.5*I*(conj(u)*prevP-conj(p)*prevU);
    prevU=u;prevP=p;
   }
  }
 }
 for(int a=0;a<num;a++){
  double wave=a?(a+1)*.05:0,initial=predict(wave,s,mu,alpha);
  for(int n=0;n<T;n++){
  double tot=0;Z mom{},sig{};
  for(int z=0;z<N;z++){
   tot+=norm(A[a][z])*Q[n*N+z].real();
   if(z)mom+=conj(A[a][z])*A[a][z-1]*J[n*N+z];
  }
  for(int mode=0;mode<2;mode++){
  sig=0;
  double pos=mode?initial+c2*wave*.1*n/alpha:arg(mom)*L/(2*pi),j=floor(pos/dt),f=pos/dt-j;
  for(int z=0;z<N;z++)sig+=A[a][z]*S[n*N+z]*polar(1.,j*dt*q(z))*((1-f)+polar(f,dt*q(z)));
  cout<<setprecision(16)<<mode<<" "<<a<<" "<<n<<" "<<pos<<" "<<tot<<" "<<abs(mom)/tot<<" "<<arg(sig)<<" "<<abs(sig)<<" "<<c<<endl;
 }
}
}}
