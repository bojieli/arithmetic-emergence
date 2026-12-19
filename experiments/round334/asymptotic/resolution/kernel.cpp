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
 int n,nq;
 double c,m[2];
 cin>>n>>nq>>c>>m[0]>>m[1];
 cout<<setprecision(17);
 for(int family=0;family<2;family++){
  double ws=family?10.:12.,wp=family?6.:5.;
  vector<double> coeff(3*n*n+1);
  double norm=radial(0,ws,nq)*radial(0,wp,nq);
  for(int j=0;j<int(coeff.size());j++){
   double k=2*M_PI*sqrt(double(j))/side;
   coeff[j]=radial(k,ws,nq)*radial(k,wp,nq)/norm/pow(side,3);
  }
  array<int,4> ds={family?18:24,family?28:30,54,60};
  vector<array<double,4>> tr(2*n*n+1);
  for(int x=1;x<=n;x++)for(int y=0;y<=n;y++){
   double k=2*M_PI*x/side;
   for(int d=0;d<4;d++)tr[x*x+y*y][d]-=(y?4.:2.)*k*sin(k*ds[d]);
  }
  for(int l=0;l<2;l++)for(int L:{8,16,32,64,128}){
   double B=L*m[l]; long double total[5][4][3]={};
   for(int z=0;z<=n;z++){
    double kw=2*M_PI*z/side;
    for(int i=1;i<int(tr.size());i++)if(tr[i][0]||tr[i][1]||tr[i][2]||tr[i][3]){
     int u=i+z*z;
     double k2=u*pow(2*M_PI*c/side,2),b=sqrt(k2+B*B);
     double c1=cos(60*b),s1=sin(60*b),s2=sin(4*b),c2=cos(4*b);
     for(int j=0;j<5;j++){
      double a=kw*(j==4?0:(j%2?1.:1.0625)),v=j<2?-a:a;
      double q=k2-a*a,g=8*sinc(4*(v-a));
      double p=cos(60*a)*c1,r=sin(60*a)*s1;
      double t=sin(4*v)*c2,h=cos(4*v)*s2;
      double kernel=(g+(a/b-1)*(p-r)*(t+h)/(v+b)-(1+a/b)*(p+r)*(t-h)/(v-b))*B*B/(B*B+q);
      double w=(z?2:1)*coeff[u];
      for(int d=0;d<4;d++){
       double y=w*tr[i][d];
       total[j][d][0]+=y*g;total[j][d][1]+=y*g*q;total[j][d][2]+=y*kernel;
      }
     }
    }
   }
   for(int j=0;j<5;j++)for(int d=0;d<4;d++){
    cout<<family<<" "<<l<<" "<<L<<" "<<j<<" "<<ds[d]<<" "<<B;
    for(auto v:total[j][d])cout<<" "<<double(v);
    cout<<"\n";
   }
  }
 }
}
