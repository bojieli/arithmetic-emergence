#include <iostream>
#include <iomanip>
#include <vector>
#include <array>
#include <cmath>
using namespace std;
const double side=150;
double sinc(double x){return x==0?1:sin(x)/x;}
double profile(double x){return x>=3?0:exp(-.5*x*x)*(x<=2.5?1:.5+.5*cos(2*M_PI*(x-2.5)));}
double radial(double k,double w,int n){
 double total=0.;
 for(int j=1;j<n;j++){
  double r=3.*j/n,f=profile(r)*w*r;
  total+=(j%2?4.:2.)*f*f*sinc(k*r*w);
 }
 return 4*M_PI*w*total/n;
}
int main(){
 int cutoff,quad;
 double c;
 cin>>c>>cutoff>>quad;
 cout<<setprecision(17)<<radial(0,12,quad)<<"\n";
 for(int w:{5,6,10,12})for(int D:{2,4}){
  int R=w*3*D;vector<double> env(3*(R+2)*(R+2)+1);
  for(int k=0;k<(int)env.size();k++)env[k]=profile(sqrt(double(k))/D/w);
  long double c0=0.,c1=0.,c2=0.;
  for(int x=0;x<=R;x++)for(int y=0;y<=R;y++)for(int z=-R;z<=R;z++){
   int i=x*x+y*y+z*z;double v=env[i]*(x?2:1)*(y?2:1);
   c0+=v*env[i];c1+=v*env[i+2*z+1];c2+=v*env[i+4*z+4];
  }
  cout<<w<<" "<<D<<" "<<double(c0)<<" "<<double(c1/c0)<<" "<<double(c2/c0)<<"\n";
 }
 for(int family=0;family<2;family++){
  double ws=family?10.:12.,wp=family?6.:5.;
  int np;cin>>np;
  vector<array<double,3>> speeds(np);
  for(auto &j:speeds)cin>>j[0]>>j[1]>>j[2];
  vector<double> coeff(3*cutoff*cutoff+1);
  double norm=radial(0,ws,quad)*radial(0,wp,quad);
  for(int j=0;j<int(coeff.size());j++){
   double k=2*M_PI*sqrt(double(j))/side;
   coeff[j]=radial(k,ws,quad)*radial(k,wp,quad)/norm/pow(side,3);
  }
  for(int d: family?array<int,2>{18,28}:array<int,2>{24,30}){
   vector<double> radial(2*cutoff*cutoff+1);
   for(int x=1;x<=cutoff;x++)for(int y=0;y<=cutoff;y++){
    double k=2*M_PI*x/side;
    radial[x*x+y*y]-=(y?4.:2.)*k*sin(k*d);
   }
   for(int m=0;m<np;m++){
    long double total=0.;
    for(int z=0;z<=cutoff;z++){
     double kw=2*M_PI*z/side,a=kw*speeds[m][0],j=kw*speeds[m][1],p=kw*speeds[m][2];
     for(int i=1;i<int(radial.size());i++)if(radial[i]){
      int u=i+z*z;
      double b=c*2*M_PI*sqrt(double(u))/side;
      double kernel=8*(cos(p)*sinc(4*(j-a))+.5*(a/b-1)*cos(p+60*(a+b))*sinc(4*(j+b))
            -.5*(1+a/b)*cos(p+60*(a-b))*sinc(4*(j-b)))/(b*b-a*a);
      total+=(z?2:1)*radial[i]*coeff[u]*kernel;
     }
    }
    cout<<family<<" "<<m<<" "<<d<<" "<<double(total)<<"\n";
   }
  }
 }
}
