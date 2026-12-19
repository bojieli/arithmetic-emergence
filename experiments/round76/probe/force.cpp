#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
constexpr int L=181*61*61;
int main(){
 vector<double> u(L);
 for(int base:{1,3}){
 FILE *f=fopen(base==1?"1.bin":"3.bin","rb");if(!f)return 1;
 for(int level=0;level<=3;level++)for(int i=base;i<=base+1;i++)for(int sign:{1,-1,0})for(int k=0;k<2;k++){
  if(fread(u.data(),8,L,f)!=L)return 2;
  for(double width:{.5,1.,2.})for(int R:{8,12,16,20,24}){
   double norm=0,d=0;
   int m=int(30*width);
   for(int z=0;z<=m;z++)for(int y=0;y<=m;y++)for(int x=0;x<=m;x++){
    int l=x*x+y*y+z*z;if(l>m*m)continue;
    double w=exp(-.02*l/(width*width))*(z?2:1)*(y?2:1);
    norm+=w*(x?2:1);
    int t=(z*61+y)*181;
    d+=w*.2*x/(width*width)*(u[t+5*R+x]-u[t+abs(5*R-x)]);
   }
   printf("%d %d %d %d %g %d %.17g\n",level,i,sign,k,width,R,-d/norm*4*M_PI*1.01*R*R);
  }
 }
 if(fgetc(f)!=EOF)return 3;fclose(f);
 }
}
