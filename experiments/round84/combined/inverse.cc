// Independent static susceptibility. Fold signs into cosine pairs, then collect
// frequencies by their projections onto each ray.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cassert>
using namespace std;
constexpr int S=181;
int main(int argc,char**argv){
 const int N=atoi(argv[1]),M=N/2+1;
 const double pi=acos(-1.),D=1/pow(.19671567867310397,2),A=84.7944954564049,
  ratio=1-(16-.2*log(A))/D,
  h00=D-.8+.2*log(A),h11=D-.8+.2*log(A*ratio),
  b=h00+h11, Z=.5+D/b;
 assert(N>360&&N%2==0&&abs(h00*h11-D*D)<1e-9);
 const double q=1.0004/(12+8./75),w1=.25+25*q/9,w5=1-37*q/9;
 vector<double> lam(M),cs(M),co(M*S),w(M),f(3*N*3);
 for(int k=0;k<M;k++){
  lam[k]=4*w5*pow(sin(5*pi*k/N),2)+4*w1*pow(sin(pi*k/N),2);
  cs[k]=cos(10*pi*k/N);
  w[k]=(k&&k<M-1?2.:1.);
  for(int t=0;t<S;t++)co[k*S+t]=cos(2*pi*k*t/N);
 }
 vector<double>s(S*S*S),tx(S*S),ty(S);double sum=0,shell=0;
 for(int x=0;x<S;x++)for(int y=0;y<S;y++)for(int z=0;z<S;z++){
  int r=x*x+y*y+z*z; double r2=.04*r;
  if(r2<=64)sum+=s[(x*S+y)*S+z]=exp(-r2/(2*1.6*1.6))*(x?2:1)*(y?2:1)*(z?2:1);
  if(140*140<r&&r<180*180)shell+=s[(x*S+y)*S+z]=pow(sin(pi*(sqrt(r)-140)/40),4)*(x?2:1)*(y?2:1)*(z?2:1);
 }
 for(int x=0;x<S;x++)for(int y=0;y<S;y++)for(int z=0;z<S;z++){
   double&v=s[(x*S+y)*S+z];
   v/=(x*x+y*y+z*z<=1600?sum:-shell)*pow(.2*N,3);
 }

 double zero=0;
 for(int i=0;i<M;i++){
  fill(tx.begin(),tx.end(),0.);
  for(int x=0;x<S;x++)for(int p=0;p<S*S;p++)tx[p]+=s[x*S*S+p]*co[i*S+x];
  for(int j=0;j<=i;j++){
   fill(ty.begin(),ty.end(),0.);
   for(int y=0;y<S;y++)for(int z=0;z<S;z++)ty[z]+=tx[y*S+z]*co[j*S+y];
   for(int k=0;k<=j;k++){
    double a=0;
    for(int z=0;z<S;z++)a+=ty[z]*co[k*S+z];
    if(!i&&!j&&!k){zero=a;continue;}
    double l=lam[i]+lam[j]+lam[k]+8*q*(1-cs[i]*cs[j]*cs[k]);
    a*=w[i]*w[j]*w[k]*(Z/l+(1-Z)/(l-b));
    // Average over permutations to save work and retain the individual ray projections.
    a*=(i==k?1:(i==j||j==k?3:6));
    f[i]+=a/3;f[j]+=a/3;f[k]+=a/3;
    f[3*N+i+j]+=a/6;f[3*N+i-j]+=a/6;
    f[3*N+i+k]+=a/6;f[3*N+i-k]+=a/6;
    f[3*N+j+k]+=a/6;f[3*N+j-k]+=a/6;
    f[6*N+i+j+k]+=.25*a;f[6*N+i-j+k]+=.25*a;
    f[6*N+i+j-k]+=.25*a;f[6*N+i-j-k]+=.25*a;
   }
  }
 }
 assert(abs(zero*pow(.2*N,3))<1e-10);
 for(int j=0;j<3;j++)for(int p=0;p<122;p++){
  long double a=0;
  // Band 0 supports [0,N/2]. Band 1 supports [-N/2,N]. Band 2 supports [-N,3N/2].
  for(int k=-j*N/2;k<=(j+1)*N/2;k++)a+=f[3*N*j+k]*cos(2*pi*p*k/N);
  printf("%d %d %.17g\n",j+1,p,double(a));
 }
}
