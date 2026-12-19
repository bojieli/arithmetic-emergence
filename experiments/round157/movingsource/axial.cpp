#include <cmath>
#include <iostream>
#include <iomanip>
using namespace std;
int main(){
 double c[5];for(double &a:c)cin>>a;
 const int R=185;
 double v[3*R*R+1];
 for(int i=0;i<=3*R*R;i++){double d=sqrt(i)/60.;v[i]=exp(-.5*d*d)*(d<=2.5?1.:d>=3?0.:.5+.5*cos(2*M_PI*(d-2.5)));}
 long double s[4]={};
 for(int x=-180;x<=180;x++)for(int y=-180;y<=180;y++)for(int w=-180;w<=180;w++){
  int a=x*x+y*y+w*w;
  double t=c[(5+x%5)%5],b=t*t*v[a];if(b==0)continue;
  int j=0;
  for(int r:{0,1,4,5})s[j++]+=b*v[a+2*w*r+r*r];
 }
 cout<<setprecision(17);for(auto x:s)cout<<double(x/s[0])<<" ";cout<<endl;
}
