#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;
int main(int argc,char**argv){
 int L=atoi(argv[1]),q=atoi(argv[2]),J=atoi(argv[3]);
 int X=50,Y=40,W=5*L;
 double tau=2*acos(-1.);
 auto id=[=](int x,int y,int z,int w){
  if(J==1){w-=z*L;z=0;}
  return (((((x+X)%X)*Y+(y+Y)%Y)*J+(z+100)%J)*W+(w+30*W)%W);
 };
 int a,b,origin,mask;
 double alpha,pp[50],pm[50];
 while(scanf("%d%d%d%d%lf",&a,&b,&origin,&mask,&alpha)==5){
  for(double &x:pp)if(scanf("%lf",&x)!=1)return 1;
  for(double &x:pm)if(scanf("%lf",&x)!=1)return 1;
  int s=1;
  if(b>=0)while((2*s)%5!=b)s++;
  vector<double> u(X*Y*J*W),v(u.size());
  for(int z=0;z<J;z++)for(int w=0;w<W;w++){
   if(a>=0)u[id(a,0,z,w)]=.25*cos(tau*((4*w+z*L)%W)/W+alpha);
   if(b>=0)for(int x=0;x<X;x++){
    double t=tau*((3*w+2*z*L)%W)/W;
    if(mask&1)u[id(x,2*s,z,w)]=.25*cos(t+pp[x]);
    if(mask&2)u[id(x,Y-2*s,z,w)]=.25*cos(t+pm[x]);
   }
  }
  for(int tick=0;tick<=6;tick++){
   vector<double> profiles(2*L);
   for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int z=0;z<J;z++){
    int o=id(x,y,z,0),l=id(x-1,y,z,0),r=id(x+1,y,z,0);
    int d=id(x,y-1,z-q*x,0),f=id(x,y+1,z+q*x,0);
    int lo=id(x,y,0,0),it=o-lo,ixd=d-lo,ixf=f-lo;
    if(y!=0 && y!=20){
     int k=(y>20)*L;
     for(int w=0;w<W;w++){
      int j=J==1?(w+W-origin)%L:(w+W-origin)%W;
      if(j<L)profiles[k+j]+=.2*u[o+w];
     }
    }
    if(tick==6)continue;
    for(int w=0;w<W;w++){
     double g=u[o+w];
     int dw=d+w,fw=f+w;
     if(J==1){if(ixd+w>=W)dw-=W;if(ixf+w>=W)fw-=W;}
     double sm=u[l+w]+u[r+w]+u[dw]+u[fw]+u[o+(w?w-1:W-1)]+u[o+(w+1==W?0:w+1)];
     v[o+w]=1.72*g-v[o+w]+.04*sm+(g==0?0:.004*g*log(max(1.e-100,g*g)));
    }
   }
   if(fwrite(profiles.data(),sizeof(double),2*L,stdout)!=size_t(2*L))return 2;
   u.swap(v);
  }
 }
}
