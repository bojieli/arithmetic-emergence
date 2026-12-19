#include <iostream>
#include <iomanip>
#include <cmath>
#include <algorithm>
using namespace std;
int main(){
 int d,r;double c[5];
 while(cin>>d>>r){
  for(double&v:c)cin>>v;
  int R=75*d;
  double u[320],norm=0,o1=0,o5=0;
  for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++){
   for(int w=-R;w<=R;w++){
    double a=.04*sqrt(double(x*x+y*y+w*w))/d;
    double v=a>=3?0.:c[(x+500)%5]*exp(-.5*a*a)*(a>2.5?.5+.5*cos(2*M_PI*(a-2.5)):1.);
    u[w+R]=v;norm+=v*v;if(w+R>=1)o1+=v*u[w+R-1];if(w+R>=5)o5+=v*u[w+R-5];
   }
  }
  cout<<setprecision(17)<<d<<" "<<r<<" "<<norm<<" "<<o1/norm<<" "<<o5/norm<<endl;
 }
}
