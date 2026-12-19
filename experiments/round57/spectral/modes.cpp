#include <array>
#include <algorithm>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <vector>
#include <complex>
#include <numeric>
using namespace std;
const double pi=acos(-1.),a=.1,lam=1.0335520108566285,gap=.25*lam,F=sqrt(1.3+gap);
using C=complex<double>;
struct M{
 double u=1,v=0,p=0,q=1;
 M operator*(const M &b)const{return {u*b.u+v*b.p,u*b.v+v*b.q,p*b.u+q*b.p,p*b.v+q*b.q};}
 M inv()const{return {q,-v,-p,u};}
 double det()const{return u*q-v*p;}
};
M step(double w2,double t){
 double w=sqrt(w2),s=sin(w*t),c=cos(w*t);
 return {c,s/w,-s*w,c};
}
double fun(double x){return x==0?0.:2*x*(log(abs(x))-1);}
struct Period{
 int N;
 vector<double> grid,Q;
 double T,mean;
 Period(int n):N(n),grid(n+1,0.),Q(n),mean(0){
  double h=pi/n;
  for(int i=0;i<N;i++){
   double th=(i+.5)*h,z=th-pi/2,x=cos(th);
   double dt=h/sqrt(1.4+.1*x*x*log(x*x)/(1-x*x));
   grid[i+1]=grid[i]+dt;
   double lo=(i-n/2)*h,hi=(i+1-n/2)*h;
   Q[i]=-.1*((fun(hi)-fun(lo))/h+2*log(abs(sin(z)/z)));
   mean+=Q[i]*dt;
  }
  T=grid.back();mean/=T;
 }
};
int main(){
 int N,K,J,meanmode;
 double v;
 cout<<setprecision(16);
 while(cin>>N>>K>>J>>v>>meanmode){
  Period P(K);
  const int nt=121; int count=N==11?121:11,dt=N==11?1:12;
  vector<array<C,nt>> Y(N),V(N);
  vector<double> H(N);
  H[0]=1;
  double d=sqrt(1-v*v),worst=0,maxgrowth=0,lowgrowth=0;
  cout<<"period "<<P.T<<" "<<P.mean<<"\n";
  for(int n=0;n<N;n++){
   if(n)H[n]=H[n-1]*(1.+.5/n);
   vector<M> mat(K+1);
   double omega=1.1+gap+.4*n;
   for(int i=0;i<K;i++)mat[i+1]=step(omega+(meanmode?P.mean:P.Q[i]),P.grid[i+1]-P.grid[i])*mat[i];
   M cycle=mat.back();
   worst=max(worst,abs(cycle.det()-1));
   double tr=(cycle.u+cycle.q)/2,rate=acosh(max(1.,abs(tr)))/P.T;
   maxgrowth=max(maxgrowth,rate);
   if(n<=10)lowgrowth=max(lowgrowth,rate);
   if(n<12||rate>0)cout<<"mode "<<n<<" "<<tr<<" "<<rate<<" "<<acos(clamp(tr,-1.,1.))/P.T<<"\n";
   auto transfer=[&](double t){
    int m=int(t/P.T);t-=m*P.T;
    int i=int(upper_bound(P.grid.begin(),P.grid.end(),t)-P.grid.begin())-1;
    M r=step(omega+(meanmode?P.mean:P.Q[i]),t-P.grid[i])*mat[i];
    while(m-->0)r=r*cycle;
    return r;
   };
   M w=transfer(60*d);
   C y0=Y[0][0],v0=V[0][0];
   if(n==0){y0=C(w.u,F*w.v);v0=C(w.p,F*w.q);}
   for(int t=0;t<count;t++){
    M g=transfer((60+dt*t)*d)*w.inv();
    Y[n][t]=g.u*y0+g.v*v0;
    V[n][t]=g.p*y0+g.q*v0;
   }
  }
  cout<<"verify "<<worst<<" "<<maxgrowth<<" "<<lowgrowth<<"\n";
  vector<vector<double>> basis(J+1,vector<double>(N));
  for(int i=0;i<=J;i++){
   double r=5.*i/J,t=a*r*r;
   double f=sqrt((i==0||i==J?1.:i%2?4.:2.)*(5./J)/3*4*pow(a,1.5)/sqrt(pi)*r*r*exp(-t));
   double u=0,v=1;
   for(int n=0;n<N;n++){
    basis[i][n]=v*f/sqrt(H[n]);
    double w=((2*n+1.5-t)*v-(n+.5)*u)/(n+1);
    u=v;v=w;
   }
  }
  for(int R:{2,4,5,6,8}){
   double x=a*R*R,C0=erf(sqrt(x))-2*sqrt(x/pi)*exp(-x);
   vector<double> coeff(N);
   coeff[0]=C0;
   double u=0,b=1.;
   for(int n=1;n<N;n++){
    coeff[n]=2*pow(x,1.5)*exp(-x)*b/(sqrt(pi)*n*sqrt(H[n]));
    double w=((2*n+.5-x)*b-(n+.5)*u)/n;
    u=b;b=w;
   }
   for(int lim:{1,2,4,11,26,101,401,1601}){
    if(lim>N)continue;
    double mass=0,kin=0;
    for(int n=0;n<lim;n++){
      mass+=coeff[n]*coeff[n];
      kin+=coeff[n]*coeff[n]*.4*n;
    }
    cout<<"weight "<<R<<" "<<lim<<" "<<C0<<" "<<mass/C0<<" "<<kin<<"\n";
    double initial=0.;
    for(int t=0;t<count;t++){
     double total=0.,field=0.,inner=0.,inside=0.;
     for(int n=0;n<lim;n++){
      field+=norm(Y[n][t])*coeff[n]*coeff[n];
      total+=(norm(Y[n][t])+norm(V[n][t]))*coeff[n]*coeff[n];
     }
     for(int i=0;i<=J;i++){
      C u=0.,p=0.;
      for(int n=0;n<lim;n++){
       u+=basis[i][n]*coeff[n]*Y[n][t];
       p+=basis[i][n]*coeff[n]*V[n][t];
      }
      inner+=norm(u);inside+=norm(u)+norm(p);
     }
     if(!t)initial=total;
     cout<<"read "<<R<<" "<<lim<<" "<<t*dt<<" "<<inside/total<<" "<<total/initial<<" "<<inside/initial<<" "<<inner/field<<"\n";
    }
   }
  }
  cout<<"done\n";
 }
}
