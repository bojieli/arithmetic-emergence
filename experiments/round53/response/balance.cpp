// Independent full Cartesian evolution over the exact finite support.
#include <vector>
#include <cmath>
#include <iostream>
#include <algorithm>
using namespace std;
const int R=86,L=2*R+1,N=L*L*L;
int ix(int i,int j,int k){return ((i+R)*L+j+R)*L+k+R;}
double V(double x){return x?.05*x*x*(1-2*log(abs(x))):0.;}
double F(double x){return x?.2*x*log(abs(x)):0.;}
double K(const vector<double>& x,int i){
 double y=x[i];
 for(int h:{1,L,L*L})for(int j:{-1,1}){
   y+=.25*(x[i]-x[i+h*j]);
   y+=x[i]-x[i+5*h*j];
 }
 return y;
}
int main(){
 vector<double> u(N),p(N),next(N),J(N);
 cout.precision(17);
 for(int t=0;t<14;t++){
   int r=max(25,10+5*t);
   for(int x=-r;x<=r;x++)for(int y=-r;y<=r;y++)for(int z=-r;z<=r;z++){
      int j=ix(x,y,z);double d=.04*(x*x+y*y+z*z);
      J[j]=d<=4.00001?.00345445556640625*pow(sin(M_PI*t/100.),2)*sin(2*M_PI*28*t/400)*exp(-d/1.28):0.;
      next[j]=2*u[j]-p[j]+.04*(-K(u,j)+F(u[j])+J[j]);
   }
   long double incoming=0.,work=0.,defect=0.,energy_change=0.;
   for(int x=-20;x<=20;x++)for(int y=-20;y<=20;y++)for(int z=-20;z<=20;z++){
     int j=ix(x,y,z);double a=p[j],b=u[j],c=next[j],k=K(u,j),k0=K(p,j);
     energy_change+=.02*(25*((c-b)*(c-b)-(b-a)*(b-a))+c*k-b*k0+V(c)-V(a));
     work+=.02*J[j]*(c-a);
     defect+=.02*(F(b)*(c-a)+V(c)-V(a));
     incoming+=.02*(a*k-b*k0);
   }
   cout<<t<<" "<<u[ix(20,0,0)]<<" "<<work<<" "<<-incoming<<" "<<energy_change<<" "<<defect<<" "<<energy_change-work-defect-incoming<<"\n";
   p.swap(u);u.swap(next);
 }
}
