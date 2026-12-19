#include <initializer_list>
#include <cstdio>
#include <cmath>
int main(){
 for(int n:{8,16,32})for(double b:{0.,2.,4.,6.,8.,10.}){
   double d=b*sqrt(.1),sum=0;
   for(int i=0;i<6*n;i++)for(int j=0;j<6*n;j++)for(int k=0;k<7*n;k++){
      double u=(i+.5)/n,v=(j+.5)/n,y=(k+.5)/n;
      double A=u*u+(y-d/2)*(y-d/2),B=v*v+(y+d/2)*(y+d/2);
      sum+=A>B?exp(-A)*((y-d/2)*(2+A-B)-2*y):exp(-B)*(-(y+d/2)*(2+B-A)+2*y);
   }
   printf("%d %g %.12g\n",n,b,sum*8/(n*n*n)*sqrt(M_PI/.1)*.75/2.);
 }
}
