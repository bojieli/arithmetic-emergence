// Linear propagation independent of the projected-polynomial implementation.
#include <cmath>
#include <cstdio>
#include <vector>
using namespace std;
const int X=10,Y=25,W=280,N=X*Y*W*5;
constexpr double h=.19671567867310397,tau=6.283185307179586;
int site(int x,int y,int w,int z){
 return 5*((((w+W)%W)*X+(x+X)%X)*Y+(y+Y)%Y)+(z+200)%5;
}
int main(){
 const double clock[8]={35.193,-35.16,-84.74,-84.68,-35.24,35.25,84.759,84.787};
 vector<double>now(N),prev(N);
 for(int step=0;step<26;step++){
   if(step<2)for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int z=0;z<5;z++){
     if((x*7+y*11)%4<1?step==1:step==0)
        now[site(x,y,-5,z)]+=.05*cos(tau*z/5+.17*x+1.32*y+.77*sin(.07*x*y));
     if(step==0)now[site(x,y,5,z)]+=.8*cos(.65*x+1.3*y+.18*x*y);
   }
   double u=fabs(clock[(7+step)%8]),fp=.1*log(u*u)-.8;
   if(u<60)fp-=.2*1.9932388495541742*(u-35.207678554106884)/35.207678554106884;
   for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int w=0;w<W;w++)for(int z=0;z<5;z++){
      int a=site(x,y,w,z);double g=now[a];double lap=0;
      for(int r:{-5,-1,1,5}){
         double k=abs(r)==1?.25:1.;
         lap+=k*(now[site(x+r,y,w,z)]+now[site(x,y+r,w,z+x*r)]+now[site(x,y,w+r,z)]-3*g);
      }
      prev[a]=2*g-prev[a]+h*h*(lap+fp*g);
   }
   swap(now,prev);
   double G=0,re=0,im=0;
   for(int c:{-1,1})for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int w=-1;w<=1;w++)for(int z=0;z<5;z++)
       G-=c*(2-abs(x))*(2-abs(y))*(2-abs(w))*now[site(c+x,y,w,z)]/320;
   for(int x=-5;x<5;x++)for(int y=-5;y<5;y++)for(int z=0;z<5;z++){
      double v=cos(tau*z/5)*now[site(x,5*y,0,z)]/500;
      re+=v*cos(tau*y/5);im-=v*sin(tau*y/5);
   }
   double sig[3]={G,re,im};fwrite(sig,8,3,stdout);
   if(step<3)fwrite(now.data(),8,X*Y*5,stdout);
 }
}
