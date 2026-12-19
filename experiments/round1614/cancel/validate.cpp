#include "rotation.h"
#include <random>
#include <cstdio>
using namespace std;
int main(){
 double worst=0,minratio=1e10;
 for(int seed=4001;seed<=4008;seed++){
 mt19937_64 rng(seed);normal_distribution<double> normal;
 double dis[4][125],vel[4][125];
 for(int c=0;c<4;c++)for(int j=0;j<125;j++){dis[c][j]=normal(rng);vel[c][j]=.4*normal(rng);}
 for(int c=0;c<4;c++)for(int j=0;j<25;j++){
  double a=0,b=0;
  for(int y=0;y<5;y++){a+=dis[c][25*y+j];b+=vel[c][25*y+j];}
  for(int y=0;y<5;y++){dis[c][25*y+j]-=a/5;vel[c][25*y+j]-=b/5;}
 }
 Rotation rotation(dis[0],vel[0]);
 for(double h:{2./3,.4,1./3}){
  double flux[5]={};
  for(int i=1;i*h<100;i++){
   double r=i*h;
   double p=clamp((r<9.?9.-r:r-11.)/9.,0.,1.);
   double theta=M_PI/2*p*p*p*(10+p*(-15+6*p));
   for(int c=0;c<5;c++){
    double kinetic=0,charge[2]={},sum[25]={},dv=0;
    for(int j=0;j<125;j++){
     double v=vel[0][j],u=rotation.velocity(v,r,c,j);
     if(c==1||c==3){
      double delta=u-rotation.velocity(v,r,c+1,j);
      double expected=2*sin(theta)*rotation.axis[j]*(r<9.?1.:(c==1?1.:-1.)/3.6);
      worst=max(worst,abs(delta-expected));
     }
     kinetic+=u*u-v*v;
     sum[j%25]+=u-v;
     dv+=dis[0][j]*u;
     if(r>=9 && r<=11 && u!=v)return 1;
     for(int m=1;m<=2;m++)for(int z=0;z<5;z++)
      charge[m-1]+=(u-v)*m*sin(2*M_PI*m*(j%5-z)/5)*dis[0][j-j%5+z]/25;
    }
    flux[c]+=h*r*r*r*exp(-pow(r*1.75/20,2))*dv;
    for(double x:sum)worst=max(worst,abs(x));
    worst=max({worst,abs(kinetic),abs(charge[0]),abs(charge[1])});
   }
  }
  if(!(flux[3]<flux[4] && flux[1]>flux[2]))return 2;
  minratio=min(minratio,(flux[1]-flux[2])/(flux[4]-flux[3]));
  printf("%d %.10g %.12g %.12g\n",seed,h,flux[1]-flux[2],flux[3]-flux[4]);
 }
 }
 printf("max absolute error %.12g minimum ratio %.12g\n",worst,minratio);
 return !(worst<1e-11 && minratio>1);
}
