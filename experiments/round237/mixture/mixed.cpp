#include <cmath>
#include <complex>
#include <vector>
#include <array>
#include <iostream>
#include <iomanip>
using namespace std;
constexpr int N=100,V=N*N*5,A=5*V;
constexpr double k=.20890894205034952,C=12*(1+k),gam=.032;
using Z=complex<double>;
using Grid=vector<double>;
double fp[4];
struct Graph{
 vector<array<int,12>> Q;
 double weight[12];
 Graph(bool blend):Q(A){
  for(int w=0;w<N;w++)for(int y=0;y<N;y++)for(int x=0;x<5;x++)for(int z=0;z<5;z++){
   int s=x+5*(y+N*w)+V*z;
   for(int h=0;h<4;h++){
    int shift=(h%2?-1:1)*(h<2?1:(blend?4:5));
    Q[s][3*h]=s+((x+shift+5)%5-x);
    Q[s][3*h+1]=s+5*((y+shift+N)%N-y)+V*((z+x*shift+50)%5-z);
    Q[s][3*h+2]=s+5*N*((w+shift+N)%N-w);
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
struct Design{int r,m,law;double amp,re,im,lag,v[5];};
array<Z,2> propagate(const Design&d,int s,int t,const Graph&bare,const Graph&blend,double aFull){
 Grid q(A),p(A),delta(V),b(V),src(V),back(A),lap(A);
 vector<Z> basis(A);
 for(int w=0;w<N;w++)for(int y=0;y<N;y++)for(int x=0;x<5;x++)for(int z=0;z<5;z++){
  int j=x+5*(y+N*w)+V*z;
  double B=cos(2*M_PI*w/N);Z h=polar(d.v[x],2*M_PI*(double(y*d.m)/N+double(z*d.r)/5));
  q[j]=d.amp*(s*B+t*h.real());
  p[j]=d.amp*(s*B*d.lag+t*(d.re*h.real()-d.im*h.imag()));
  basis[j]=2.*conj(h)/(5.*N);
 }
 array<Z,2> result;
 for(int h=0;h<80;h++){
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
    for(int law=0;law<2;law++)for(int a=0;a<12;a++){
     const auto &E=law?bare:blend; double frac=law?aFull:1-aFull;
     int l=E.Q[j][a],y=l%V;
     double diff=(q[j]-delta[i])-(q[l]-delta[y]);
     f+=frac*E.weight[a]*(b[i]+b[y])*diff;m+=.5*frac*E.weight[a]*diff*diff;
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
  if(h==39||h==79){
   vector<Z> Cw(N);
   for(int j=0;j<A;j++)Cw[(j%V)/(5*N)]+=basis[j]*q[j];
   double coeff=0.;
   for(int w=0;w<N;w++){
    double current=0.;
    for(int hop:{-5,-1,1,5})current+=.1*hop*(abs(hop)==1?k:1.)*imag(conj(Cw[w])*Cw[(w+hop+N)%N]);
    coeff-=2*sin(2*M_PI*w/N)*current/N;
   }
   result[h==79]=Z(coeff/(d.im*d.amp*d.amp/.2),0.);
  }
 }
 return result;
}
int main(){
 for(double&v:fp)cin>>v;
 int n;cin>>n;vector<Design> jobs(n);
 for(auto&d:jobs){
  cin>>d.r>>d.m>>d.law>>d.amp>>d.re>>d.im>>d.lag;
  for(double&x:d.v)cin>>x;
 }
 Graph bare(false),blend(true);
 vector<array<Z,2>> out(4*n);
 #pragma omp parallel for schedule(dynamic)
 for(int a=0;a<4*n;a++){
  int s=a%2?-1:1,t=a%4<2?1:-1;
  Design d=jobs[a/4];
  out[a]=propagate(d,s,t,bare,blend,d.law/1000.);
 }
 cout<<setprecision(17);
 for(int a=0;a<n;a++){
  for(int t=0;t<2;t++){
   Z x=(out[a*4][t]-out[a*4+1][t]+out[a*4+2][t]-out[a*4+3][t])/(4*gam*jobs[a].amp);
   cout<<x.real()<<" "<<x.imag()<<" ";
  }
  cout<<"\n";
 }
}
