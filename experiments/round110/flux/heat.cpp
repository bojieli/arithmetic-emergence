#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
const double pi=acos(-1.),k=.20890894205034952;
struct Spectrum{
 int n;
 vector<double> eig,wt,D;
 Spectrum(int size,bool full):n(size){
  for(int i=0;i<=n/2;i++){
   double a=pi*i/n;
   eig.push_back(4*(k*pow(sin(a),2)+pow(sin(5*a),2)));
   wt.push_back((i==0||2*i==n?1.:2.)/n);
   if(full)for(int j=0;j<6;j++)D.push_back(sin(2*a)*sin(2*a*(20<<j)));
  }
 }
 double heat(double t,double *f=nullptr){
  double s=0;
  for(int i=0;i<=n/2;i++){
   double a=wt[i]*exp(-t*eig[i]);s+=a;
   if(f)for(int j=0;j<6;j++)f[j]+=a*D[6*i+j];
  }
  return s;
 }
};
int main(int argc,char**argv){
 int n=atoi(argv[1]),m=atoi(argv[2]);
 Spectrum S(n,true);vector<Spectrum> A;
 for(int a:{20,100,400,1600})A.emplace_back(a,false);
 double out[11][6]={};
 for(int i=-14*m;i<=23*m;i++){
  double t=exp(double(i)/m),f[6]={},p=S.heat(t,f),dt=t/m;
  double c[4];for(int a=0;a<4;a++)c[a]=A[a].heat(t);
  for(int z=0;z<11;z++){
   int d=(z<4?z+2:z<9?4:3);
   double mu=z<9?4.209447710329612e-15:z==9?.0001:.001;
   double axis=(14.50690730460419845-mu)/(4*d*(1+k));
   double b=dt*exp(-mu*t/axis)/axis;
   if(z<4||z>=9)b*=pow(p,d-1);
   else b*=p*p*(z==8?1./100:c[z-4]);
   for(int j=0;j<6;j++)out[z][j]+=f[j]*b;
  }
 }
 for(auto &v:out){for(double x:v)printf("%.17g ",x);puts("");}
}
