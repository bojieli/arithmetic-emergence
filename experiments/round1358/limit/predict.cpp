#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Z=complex<double>;
int main(int argc,char**argv){
 int L=atoi(argv[1]),M=atoi(argv[2]);
 vector<double> rad(M+1),lap(M+1),sine(3*M+1);
 for(int r=1;r<L;r++){
  double f=.5*r*exp(-.5*r*r/4900.);
  for(int j=1;j<=3*M;j++){
   double v=sin(M_PI*j*r/L);
   sine[j]+=v/r;
   if(j<=M)rad[j]+=f*v*2/L;
  }
 }
 auto S=[&](int i){return i<0?-sine[-i]:sine[i];};
 for(int j=1;j<=M;j++){
  double s=pow(sin(M_PI*j/(2*L)),2);
  lap[j]=4*s*(1+s/3);
 }
 vector<double> coeff;
 for(int a=1;a<=M;a++)for(int b=1;b<=M;b++)for(int c=1;c<=M;c++)
  coeff.push_back(rad[a]*rad[b]*rad[c]*.25*(S(a+b-c)+S(a+c-b)+S(b+c-a)-S(a+b+c)));
 for(int N:{25,51,101})for(double dt:{0.,.0125,.00625,.003125,.0015625,.00078125,.000390625}){
  int K=N/2;
  double mass[52],angle[52][64],amp[52][64];
  for(int j=1;j<=K;j++){
   mass[j]=sqrt((5-sqrt(5.))/16)*sin(M_PI*j/N)/sin(M_PI/N);
   for(int a=1;a<=M;a++){
    double omega=sqrt(mass[j]*mass[j]+lap[a]); double phi=dt?2*asin(dt*omega/2):omega;
    angle[j][a]=phi;angle[j][a+M]=-phi;
    amp[j][a]=.5*(1-mass[j]*(dt?dt/sin(phi):1./omega));amp[j][a+M]=1-amp[j][a];
   }
  }
  for(int i=3;i<K;i++)for(int j=i;j<K;j++){
   int k=N-i-j;if(k<j||k>=K)continue;
   double mult=i==k?1:(i==j||j==k?3:6);
   double w=-.5*N*mult*(mass[i]*mass[i]+mass[j]*mass[j]+mass[k]*mass[k])/3;
   Z acc[10]={},end[10]={};
   for(int a=1;a<=2*M;a++)for(int b=1;b<=2*M;b++)for(int c=1;c<=2*M;c++){
    double factor=w*coeff[(((a-1)%M)*M+(b-1)%M)*M+(c-1)%M]*amp[i][a]*amp[j][b]*amp[k][c];
    if(abs(factor)<1e-19)continue;
    double phi=angle[i][a]+angle[j][b]+angle[k][c];
    Z block=polar(1.,phi*(dt?round(100/dt):100.));
    Z first=factor*(block-Z(1))*(dt?dt/(Z(1)-polar(1.,-phi)):Z(0,-1/phi));
    Z last=block;
    for(auto &v:end){v+=.5*dt*factor*(Z(1)-last);last*=block;}
    for(auto &z:acc){z+=first;first*=block;}
   }
   Z total=0;
   printf("%d %.8g %d %d %d",N,dt,i,j,k);
   for(auto z:acc){total+=z;printf(" %.17g %.17g",total.real(),total.imag());}
   for(auto z:end)printf(" %.17g %.17g",z.real(),z.imag());
   puts("");
  }
 }
}
