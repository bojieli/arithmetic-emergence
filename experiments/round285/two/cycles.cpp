#define main calibration_main
#include "real.cpp"
#undef main

int main(){
 cout<<setprecision(17);
 for(int m:{5,7,9,11})for(int q:{1,2,-1,0})for(int a=1;a<m;a++)for(int b=0;b<m;b++)for(int j=0;j<m;j++){
  if(q==0&&m>5) continue;
  cout<<m<<' '<<q<<' '<<a<<' '<<b<<' '<<j;
  trial(m,q,b,1,m,.032,a,j,.2,.06,0.);
 }
}
