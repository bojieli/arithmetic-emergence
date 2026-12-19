#include "tile.inc"
#include <vector>
#include <algorithm>
using Row=vector<double>;
const double dt=.025,e=.125,k=K/64,J=1+K-k;
struct Reduced{
 int L,W,N;
 vector<array<int,18>>a;
 Row u,p,c,q,v,b,d,src;
 Reduced(int len):L(len),W(len==12?12:10),N(L*L*W),a(N),u(N),p(N),c(N),q(N),v(N),b(N),d(N),src(N){
  auto ind=[&](int x,int y,int z){return ((x+L)%L*L+(y+L)%L)*W+(z+W)%W;};
  for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<W;z++){
   auto &r=a[ind(x,y,z)];int j=0;
   for(int h:{1,-1,4,-4,5,-5}){r[j++]=ind(x+h,y,z);r[j++]=ind(x,y+h,z);r[j++]=ind(x,y,z+h);}
  }
 }
 double lap(const Row& h,int i){
  double z=0;
  for(int l=0;l<6;l++)z+=k*(h[i]-h[a[i][l]])+J*(h[i]-h[a[i][l+12]]);
  return z;
 }
 void solve(double m,double h,double gamma){
  for(auto s:{&u,&p,&c,&q})fill(s->begin(),s->end(),0.);
  u[0]=h/m;c[0]=h;
  for(int n=0;n<=1;n++){
   double gn=g[n],fac=dt*gn*gn/(e*e)*(n?1:.5);
   for(int i=0;i<N;i++){
    v[i]=u[i]-lap(u,i)/C;
    double S=gn*v[i],f=1/sqrt(1+S*S);
    b[i]=S*f;d[i]=gn*f*f*f;
   }
   for(int i=0;i<N;i++){
    double f=0,mix=0;
    for(int l=0;l<12;l++){
     int j=a[i][l];double dv=v[i]-v[j],dc=c[i]-c[j],w=(l<6?.8:.2)*k;
     f+=w*((b[i]+b[j])*dv+.5*d[i]*(dv*dv+(m-1)/(m*m)*dc*dc));
     mix+=w*(b[i]+b[j])*dc;
    }
    src[i]=gamma*f-pow(e,4)*pow(gn*v[i],5)/gn;
    q[i]+=fac*(-lap(c,i)+gamma*mix);
   }
   for(int i=0;i<N;i++)p[i]+=fac*(-lap(u,i)+src[i]-lap(src,i)/C);
   for(int i=0;i<N;i++){
    u[i]+=dt*p[i]/(gn*g[n+1]);c[i]+=dt*q[i]/(gn*g[n+1]);
   }
   cout<<u[0]+(1-1/m)*c[0]<<" ";
  }
  cout<<'\n';
 }
};
int main(){
 int L,m;double h,ga;
 Reduced a(12),b(14),c(18);
 cout<<setprecision(17);
 while(cin>>L>>m>>h>>ga)(L==12?a:L==14?b:c).solve(m,h,ga);
}
