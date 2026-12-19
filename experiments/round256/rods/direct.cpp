#include <cmath>
#include <complex>
#include <vector>
#include <array>
#include <iostream>
#include <iomanip>
using namespace std;
constexpr int N=100,V=N*5,A=5*V;
constexpr double k=.20890894205034952,C=12*(1+k),gam=.032;
using Z=complex<double>;
using Grid=vector<double>;
double fp[4];
struct Graph{
 vector<array<int,12>> Q;
 double weight[12];
 Graph(bool blend):Q(A){
  for(int w=0;w<N;w++)for(int y=0;y<1;y++)for(int x=0;x<5;x++)for(int z=0;z<5;z++){
   int s=x+5*(w)+V*z;
   for(int h=0;h<4;h++){
    int shift=(h%2?-1:1)*(h<2?1:(blend?4:5));
    Q[s][3*h]=s+((x+shift+5)%5-x);
    Q[s][3*h+1]=s+V*((z+x*shift+50)%5-z);
    Q[s][3*h+2]=s+5*((w+shift+N)%N-w);
    for(int i=0;i<3;i++)weight[3*h+i]=blend?k*(h<2?.8:.2):(h<2?k:1.);
   }
  }
 }
 double lap(const Grid&q,int i)const{
  double t=0.;
  for(int a=0;a<12;a++)t+=weight[a]*(q[i]-q[Q[i][a]]);
  return t;
 }
};
struct Design{int r,m,law;double amp,v[5];};
double propagate(const Design&d,int s,int t,int init,const Graph&bare,const Graph&E){
 Grid q(A),p(A),delta(V),b(V),src(V),back(A),lap(A),basis(A);
 double norm=0.;
 for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++){
  int j=x+5*w+V*z;
  double u=d.v[x]*cos(2*M_PI*w*d.m/N)*cos(2*M_PI*z*d.r/5);
  q[j]=d.amp*(s+t*(init==0)*u);p[j]=d.amp*(s+t*(init==1)*u);
  basis[j]=u;norm+=u*u;
 }
 for(int h=0;h<4;h++){
  for(int i=0;i<V;i++){
   double n=0.,l=0.;
   for(int j=i;j<A;j+=V){n+=q[j];lap[j]=bare.lap(q,j);l+=lap[j];}
   delta[i]=.2*l/C;
   double S=.2*n-delta[i];b[i]=S/sqrt(1+S*S);
  }
  for(int i=0;i<V;i++){
   double total=0.,m=0.;
   for(int j=i;j<A;j+=V){
    double f=0.;
    for(int a=0;a<12;a++){
     int l=E.Q[j][a],y=l%V;
     double diff=(q[j]-delta[i])-(q[l]-delta[y]);
     f+=E.weight[a]*(b[i]+b[y])*diff;m+=.5*E.weight[a]*diff*diff;
    }
    back[j]=f;total+=f;
   }
   double db=(1-b[i]*b[i])*sqrt(1-b[i]*b[i]);
   double u=b[i]/sqrt(1-b[i]*b[i]);
   src[i]=gam*.2*(total+db*m)-u*u*u*u*u;
   for(int j=i;j<A;j+=V)back[j]-=.2*total;
  }
  for(int i=0;i<V;i++){
   double l=0.;
   for(int a=0;a<12;a++)l+=bare.weight[a]*(src[i]-src[bare.Q[i][a]%V]);
   double f=src[i]-l/C;
   for(int j=i;j<A;j+=V)p[j]=2*q[j]-p[j]+.04*(fp[h%4]*q[j]-lap[j]+f+gam*back[j]);
  }
  swap(q,p);

 }
 long double total=0.;
 for(int j=0;j<A;j++)total+=basis[j]*(init?p[j]:q[j]);
 return total/(norm*d.amp);
}
int main(){
 for(double&v:fp)cin>>v;
 int n;cin>>n;Graph bare(false),blend(true);cout<<setprecision(17);
 for(int i=0;i<n;i++){
  Design d;cin>>d.r>>d.m>>d.law>>d.amp;
  for(double&x:d.v)cin>>x;
  for(int sign:{-1,1}){
   double trace=0.;
   for(int t:{-1,1})for(int a=0;a<2;a++)trace+=.5*t*propagate(d,sign,t,a,bare,d.law?blend:bare);
   cout<<trace<<" ";
  }
  cout<<"\n";
 }
}
