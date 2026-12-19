#include <cmath>
#include <cstdio>
using namespace std;
int main(){
 int blocks;
 long double dt,l,C,gamma,e;
 int w;
 while(scanf("%d%Lf%Lf%Lf%Lf%d",&blocks,&l,&C,&gamma,&e,&w)==6){
  long double a[8],b[8],c[8];
  for(int i=0;i<8;i++){
   long double U,x;
   if(scanf("%Lf%Lf",&U,&x)!=2)return 1;
   long double f=.2L*logl(fabsl(U+x))-.8L,h=.2L*logl(fabsl(U-x))-.8L;
   long double r=1-2*gamma*x/sqrtl(x*x+e*e);
   a[i]=2+.04L*((f+h)*.5L-l*r);
   b[i]=2+.04L*((f+h)*.5L-(C-l)*r);
   c[i]=.02L*(f-h);
  }
  long double u=1,p=0,v=0,r=0;
  for(int j=0;j<blocks;j++){
   for(int n=0;n<4096;n++){
    int i=n%8;
    long double y=a[i]*u+c[i]*v-p,z=b[i]*v+c[i]*u-r;
    p=u;r=v;u=y;v=z;
   }
   printf("%.17Lg ",.5L*logl(u*u+p*p+v*v+r*r));
  }
  puts("");
 }
}
