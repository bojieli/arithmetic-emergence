#include <cmath>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
int main(){
 double r=1+.04*(.2*log(84.79318771573914)-.8);
 int R,W,B;
 cout<<setprecision(17);
 while(cin>>R>>W>>B){
  int N=24*12*R*W;
  long double E=0,L=0,L2=0;
  double s[30]={};
  for(int i=0;i<N;i++){
   double l; if(!(cin>>l))abort();
   double a=1,b=0,c=0,d=1;
   for(double j:{1+r,1+1/r,1+1/r,1+r}){
    double v=j-.04*l,ap=v*a-c,bp=v*b-d;c=a;d=b;a=ap;b=bp;
   }
   double p=1-.02*l,z=(a+d)/2;
   if(abs(z)>1.000000000001)abort();
   double t=acos(min(1.,z)),f=t<1.e-7?1.:t/sin(t);
   double x=c+(d-a)*p-b*p*p;
   E+=x*f/.005; L+=l;L2+=l*l;
   double h=0;
   for(int j=1;j<30;j++){s[j]+=x;double q=2*z*x-h;h=x;x=q;}
  }
  cout<<E/N<<" "<<L/N<<" "<<L2/N;
  for(int j=1;j<30;j++)cout<<" "<<s[j]/N;
  cout<<endl;
 }
}
