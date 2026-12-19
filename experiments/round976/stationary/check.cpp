#define main dont_use
#include "testwave.cpp"
#undef main
int main(){
  double t,r;
  while(scanf("%lf%lf",&t,&r)==2){
    double B[J]={};edge(t,r,70,1,B);
    for(int k=0;k<4;k++)printf("%.17g ",B[k]*pow(r,2*k));
    puts("");
  }
}
