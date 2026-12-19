#include "tile.inc"
#include <vector>
#include <algorithm>
using Row=vector<double>;
const double dt=.025,e=.125;
struct Reduced{
 static constexpr int L=24,Y=12,W=20,nx=L*Y*W;
 vector<array<int,18>>a;
 Row u,p,c,q,v,b,d,src;
 double k,J,C0;
 Reduced(int flip):a(nx),u(nx),p(nx),c(nx),q(nx),v(nx),b(nx),d(nx),src(nx){
  auto ind=[&](int x,int y,int z){if(z<0||z>=W)x+=flip*12;return ((x+L)%L*Y+(y+Y)%Y)*W+(z+W)%W;};
  for(int x=0;x<L;x++)for(int y=0;y<Y;y++)for(int z=0;z<W;z++){
   auto &r=a[ind(x,y,z)];int j=0;
   for(int h:{1,-1,4,-4,5,-5}){r[j++]=ind(x+h,y,z);r[j++]=ind(x,y+h,z);r[j++]=ind(x,y,z+h);}
  }
 }
 double lap(const Row& h,int i){
  double z=0;for(int l=0;l<6;l++)z+=k*(h[i]-h[a[i][l]])+J*(h[i]-h[a[i][l+12]]);
  return z;
 }
 void solve(int m,double K0,double gamma,double lam,double eta,double t){
  k=K0/64;J=1+K0-k;C0=12*(1+K0);
  for(int sign:{1,-1}){
   for(auto s:{&u,&p,&c,&q})fill(s->begin(),s->end(),0.);
   double h=t*sign*5.15;
   u[0]=h/m;c[0]=h;
   for(int n=0;n<=1;n++){
    double gn=g[n],fac=dt*gn*gn/(e*e)*(n?1:.5);
    for(int i=0;i<nx;i++){
     v[i]=u[i]-lap(u,i)/C0;
     double S=gn*v[i],f=1/sqrt(1+S*S);
     b[i]=S*f;d[i]=gn*f*f*f;
    }
    for(int i=0;i<nx;i++){
     double f=0,mix=0;
     for(int l=0;l<18;l++){
      int j=a[i][l];double dv=v[i]-v[j],dc=c[i]-c[j];
      double w=l<6?k*(.8+.2*lam):l<12?k*.2*(1-lam):J*lam;
      f+=w*((b[i]+b[j])*dv+.5*d[i]*(dv*dv+(m-1.)/(m*m)*dc*dc));
      mix+=w*(b[i]+b[j])*dc;
     }
     src[i]=gamma*f-eta*pow(e,4)*pow(gn*v[i],5)/gn;
     q[i]+=fac*(-lap(c,i)+gamma*mix);
    }
    for(int i=0;i<nx;i++)p[i]+=fac*(-lap(u,i)+src[i]-lap(src,i)/C0);
    for(int i=0;i<nx;i++)u[i]+=dt*p[i]/(gn*g[n+1]),c[i]+=dt*q[i]/(gn*g[n+1]);
   }
   cout<<(u[0]+(1.-1./m)*c[0])/t<<" ";
  }
  cout<<'\n';
 }
};
int main(){
 int m;double K0,ga,l,eta,t;
 Reduced solver(0),other(1);cout<<setprecision(17);
 while(cin>>m>>K0>>ga>>l>>eta>>t){solver.solve(m,K0,ga,l,eta,t);other.solve(m,K0,ga,l,eta,t);}
}
