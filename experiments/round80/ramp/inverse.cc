// Independent static susceptibility. Fold signs into cosine pairs, then collect
// frequencies by their projections onto each ray.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cassert>
using namespace std;
constexpr int S=41;
int main(int argc,char**argv){
 const int N=atoi(argv[1]),M=N/2+1;
 const double pi=acos(-1.),D=1/pow(.19671567867310397,2),A=84.7944954564049,
  ratio=1-(16-.2*log(A))/D,
  h00=D-.8+.2*log(A),h11=D-.8+.2*log(A*ratio),
  b=h00+h11, Z=.5+D/b;
 assert(N>82&&N%2==0&&abs(h00*h11-D*D)<1e-9);
 vector<double> lam(M),co(M*S),w(M),f(3*N*3);
 for(int k=0;k<M;k++){
  lam[k]=4*pow(sin(5*pi*k/N),2)+pow(sin(pi*k/N),2);
  w[k]=(k&&k<M-1?2.:1.);
  for(int t=0;t<S;t++)co[k*S+t]=cos(2*pi*k*t/N);
 }
 vector<double>s(S*S*S),tx(S*S),ty(S);double sum=0;
 for(int x=0;x<S;x++)for(int y=0;y<S;y++)for(int z=0;z<S;z++){
  double r2=.04*(x*x+y*y+z*z);
  if(r2<=64)sum+=s[(x*S+y)*S+z]=exp(-r2/(2*1.6*1.6))*(x?2:1)*(y?2:1)*(z?2:1);
 }
 for(double &a:s)a/=sum*pow(.2*N,3);
 double zero=0;
 for(int i=0;i<M;i++){
  fill(tx.begin(),tx.end(),0.);
  for(int x=0;x<S;x++)for(int p=0;p<S*S;p++)tx[p]+=s[x*S*S+p]*co[i*S+x];
  for(int j=0;j<M;j++){
   fill(ty.begin(),ty.end(),0.);
   for(int y=0;y<S;y++)for(int z=0;z<S;z++)ty[z]+=tx[y*S+z]*co[j*S+y];
   for(int k=0;k<M;k++){
    double a=0;
    for(int z=0;z<S;z++)a+=ty[z]*co[k*S+z];
    if(!i&&!j&&!k){zero=a;continue;}
    double l=lam[i]+lam[j]+lam[k];
    a*=w[i]*w[j]*w[k]*(Z/l+(1-Z)/(l-b));
    f[i]+=a;
    f[3*N+i+j]+=.5*a;f[3*N+i-j]+=.5*a;
    f[6*N+i+j+k]+=.25*a;f[6*N+i-j+k]+=.25*a;
    f[6*N+i+j-k]+=.25*a;f[6*N+i-j-k]+=.25*a;
   }
  }
 }
 assert(abs(zero*pow(.2*N,3)-1)<1e-10);
 for(int j=0;j<3;j++)for(int p=0;p<122;p++){
  long double a=0;
  // Band 0 supports [0,N/2]. Band 1 supports [-N/2,N]. Band 2 supports [-N,3N/2].
  for(int k=-j*N/2;k<=(j+1)*N/2;k++)a+=f[3*N*j+k]*cos(2*pi*p*k/N);
  printf("%d %d %.17g\n",j+1,p,double(a));
 }
}
