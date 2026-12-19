// Verify the launch action and both template averages from separability.
// The field gradient uses a central difference in squared radius.
#include <iostream>
#include <cmath>
#include <vector>
#include <iomanip>
using namespace std;
constexpr double pi=3.14159265358979323846;
constexpr double h=.2, sigma=1.6;
double square(double x){return x*x;}
double fieldSquared(double R2,double L,double offset,double k){
 double R=sqrt(R2);
 return square((erf(R/(sqrt(2.)*sigma))/(4*pi*R)+offset/L+(R2+3*sigma*sigma)/(6*L*L*L))/(1+h*h*k));
}
int main(){
 int M,b,w;
 double speed,width,imag,eps,k,offset,cell[5];
 cout<<setprecision(17);
 while(cin>>M>>b>>w>>speed>>width>>imag>>eps>>k>>offset){
  for(double &x:cell)cin>>x;
  double L=M*h,delta=.0001;
  int R=M/2;
  vector<double> d(3*R*R+1),a(R+1),ac(R+1),y(R+1),z(R+1);
  for(int j=1;j<=3*R*R;j++){
   double t=j*h*h;
   d[j]=(fieldSquared(t-delta,L,offset,k)-fieldSquared(t+delta,L,offset,k))/delta;
  }
  double total=0,tc=0,ty=0,tz=0;
  for(int i=1-R;i<=R;i++){
   int r=b-i;if(r>=R)r-=M; // GPU index in [0,M) gives -R at the half-period tie.
   int s=w-i;if(s>R)s-=M;
   double e=exp(-square(h*i/width));
   double value=e*square(cell[(i+M)%5]);
   double valuec=value*cos(2*pi*i/M);
   a[abs(r)]+=r*h*value;ac[abs(r)]+=r*h*valuec;
   y[abs(i)]+=e;
   double envelope=exp(-.5*(square(h*i/width)+square(h*(i+speed)/width)));
   z[abs(s)]+=envelope;
   total+=value;tc+=valuec;ty+=e;tz+=envelope;
  }
  vector<double> yz(2*R*R+1);
  for(int i=0;i<=R;i++)for(int j=0;j<=R;j++)yz[i*i+j*j]+=y[i]*z[j];
  double ax=0,cx=0;
  for(int i=0;i<=R;i++){
   double t=0;
   for(int j=0;j<=2*R*R;j++)t+=yz[j]*d[j+i*i];
   ax+=t*a[i];cx+=t*ac[i];
  }
  cout<<ax/(total*ty*tz)<<" "<<cx/(tc*ty*tz)<<" "<<total*ty*tz*square(h*eps)*imag<<"\n";
 }
}
