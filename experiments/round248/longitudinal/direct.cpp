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
array<Z,2> propagate(const Design&d,int s,int t,const Graph&bare,const Graph&E){
 Grid q(A),p(A),delta(V),b(V),src(V),back(A),lap(A);
 vector<Z> basis(A);
 for(int w=0;w<N;w++)for(int y=0;y<N;y++)for(int x=0;x<5;x++)for(int z=0;z<5;z++){
  int j=x+5*(y+N*w)+V*z;
  double B=cos(2*M_PI*w/N);Z h=polar(d.v[x],2*M_PI*(double(w*d.m)/N+double(z*d.r)/5));
  q[j]=d.amp*(s*B+t*h.real());
  p[j]=d.amp*(s*B*d.lag+t*(d.re*h.real()-d.im*h.imag()));
  basis[j]=2.*polar(d.v[x],-2*M_PI*z*d.r/5)/(5.*N);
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
  if(h==39||h==79){
   vector<Z> Cw(N),Pw(N);vector<double> mw(N),bw(N);
   for(int j=0;j<A;j++){
    int w=(j%V)/(5*N);
    Cw[w]+=basis[j]*q[j];Pw[w]+=basis[j]*p[j];mw[w]+=q[j]/(25.*N);
   }
   for(int w=0;w<N;w++){
    double l=0.;
    for(int hop:{-5,-1,1,5})l+=(abs(hop)==1?k:1.)*(mw[w]-mw[(w+hop+N)%N]);
    double v=mw[w]-l/C;bw[w]=v/sqrt(1+v*v);
   }
   Z coeff=0.;
   for(int w=0;w<N;w++){
    double current=0.;
    for(int hop:{-5,-4,-1,1,4,5}){
     double neutral=abs(hop)==1?k:abs(hop)==5?1.:0.;
     double bond=!d.law?neutral:abs(hop)==1?.8*k:abs(hop)==4?.2*k:0.;
     int j=(w+hop+N)%N;
     current+=.1*hop*(neutral-gam*bond*(bw[w]+bw[j]))*imag(conj(Cw[w])*Cw[j]);
    }
    double density=imag(conj(Cw[w])*Pw[w])/.2;
    coeff+=polar(2./N,-2*M_PI*w/N)*(current/density);
   }
   result[h==79]=coeff;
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
  out[a]=propagate(d,s,t,bare,d.law?blend:bare);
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
