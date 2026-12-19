#include "common.hpp"
#include <array>
#include <cassert>
struct Cell {Z u,p;};
struct Band {Z u,p;double a,b,c,d;};
int main(int argc,char**argv){
 M=atoi(argv[1]);L=atoi(argv[2]);N=2*M+1;int mode=atoi(argv[5]);
 const int T=321;
 const double s=atof(argv[3]),mu=.75,alpha=atof(argv[4]);
 using Row=array<Z,145>;
 array<Row,9> A;
 Row X;
 for(int i=0;i<N;i++){
  double z=q(i),phase=30*hypot(mu,c*z);
  X[i]=polar(exp(-.25*sq(z/s)),phase);
  for(int a=0;a<9;a++){
   double wave=(a<=4?a:4-a)*.05,vel=c2*wave/hypot(mass,c*wave);
   double linear=30*(vel-c2*wave/hypot(mu,c*wave));
   A[a][i]=polar(exp(-.25*sq((z-wave)/s)),phase+linear*z);
  }
 }
 vector<Z> S(N*T),Q(N*T),J(N*T);
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){
  vector<vector<Band>> bands(N,vector<Band>(mode>=2?1:5));
  for(int bt=0;bt<5;bt++){
   double t,re,im,wt;if(!(cin>>t>>re>>im>>wt))abort(); if(mode>=2&&bt>0)continue;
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
    if(mode>=2){
      double p2=sq(q(i))+sq(q(j))+sq(q(z)),omega=mode==2?sqrt(mass*mass+c2*p2):mass+.5*c2*p2/mass;
      U=X[i]*X[j];
      double angle=.1*omega,co=cos(angle),si=sin(angle);
      // mode 2: KG with constant canonical launch. mode 3: one sign quadratic and p = -i omega/H u.
      double v=mode==2?alpha:omega/H;
      bands[z][bt]={U,-I*v*U,co,H*si/omega,-si*omega/H,co};
    }else {
      Z initial=mode==1?map4(L).initial_p:-I*alpha;
      bands[z][bt]={U,initial*U,a+m*b,b,h+m*(d-a)-m*m*b,d-m*b};
    }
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
 for(int a=0;a<9;a++)for(int n=0;n<T;n++){
  double tot=0;Z mom{},sig{};
  for(int z=0;z<N;z++){
   tot+=norm(A[a][z])*Q[n*N+z].real();
   if(z)mom+=conj(A[a][z])*A[a][z-1]*J[n*N+z];
  }
  double pos=arg(mom)*L/(2*pi),j=floor(pos/dt),f=pos/dt-j;
  for(int z=0;z<N;z++)sig+=A[a][z]*S[n*N+z]*polar(1.,j*dt*q(z))*((1-f)+polar(f,dt*q(z)));
  cout<<setprecision(16)<<a<<" "<<n<<" "<<pos<<" "<<tot<<" "<<abs(mom)/tot<<" "<<arg(sig)<<" "<<abs(sig)<<" "<<c<<endl;
 }
}
