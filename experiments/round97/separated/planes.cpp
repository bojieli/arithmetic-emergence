#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std;
constexpr int X=10,Y=50,W=150,D=X*Y*5,K=W*D;
constexpr double h=.19671567867310397,A=84.7944954564049,B=35.207678554106884,twopi=6.2831853071795864769;
int idx(int x,int y,int z){return (((x+10)%10)*50+(y+50)%50)*5+(z+10)%5;}
struct Links {int l[8];};
double obs(double v){return nearbyint(v*4194304.)/4194304.;}
int main(int argc,char**argv){
 int phase=atoi(argv[1]);
 vector<double> u(K),p(K),s(D);int d=5;
 vector<Links> link(D);
 double c[50],si[50];for(int i=0;i<50;i++){c[i]=cos(twopi*i/50);si[i]=sin(twopi*i/50);}
 for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int z=0;z<5;z++){
  int i=idx(x,y,z);
  s[i]=(x+y)%2?-1:1;
  link[i]={{idx(x-1,y,z),idx(x+1,y,z),idx(x,y-1,z-x),idx(x,y+1,z+x),idx(x-5,y,z),idx(x+5,y,z),idx(x,y-5,z),idx(x,y+5,z)}};
 }
 double orb[8]={A,B,-B,-A,-A,-B,B,A};
 for(int a=-1;a<5;a++)for(int b=-1;b<5;b++){
  for(int w=0;w<W;w++)for(int i=0;i<D;i++){
   double sign=(w%2?-1:1)*s[i];
   u[w*D+i]=sign*orb[phase];p[w*D+i]=sign*orb[(phase+7)%8];
  }
  if(b>=0)for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int z=0;z<5;z++)
   u[(W-d)*D+idx(x,y,z)]+=.05*c[10*((z+500-b*y)%5)];
  double peak=0;
  for(int n=0;n<26;n++){
   if(n==2&&a>=0)for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int z=0;z<5;z++)
    u[d*D+idx(x,y,z)]+=.5*c[2*((5*a*x+y)%25)]*s[idx(x,y,z)]*(d%2?-1:1);
   for(int w=0;w<W;w++){
    double*v=&u[w*D],*target=&p[w*D];
    auto d1=&u[((w+W-1)%W)*D],d2=&u[((w+1)%W)*D],d3=&u[((w+W-5)%W)*D],d4=&u[((w+5)%W)*D];
    for(int i=0;i<D;i++){
     auto J=link[i].l;
     double x=v[i],c0=copysign(fabs(x)>60?A:B,x),e=x-c0;
     peak=max(peak,fabs(e));
     double t=.25*(v[J[0]]+v[J[1]]+v[J[2]]+v[J[3]]+d1[i]+d2[i])+v[J[4]]+v[J[5]]+v[J[6]]+v[J[7]]+d3[i]+d4[i];
     double f=x*(.1*log(x*x)-8.5)-(fabs(c0)<60?1.9932388495541742*.1*e*e/c0:0.);
     target[i]=2*x-target[i]+h*h*(t+f);
    }
   }
   swap(u,p);
   double re=0,im=0;
   for(int j=-5;j<5;j++){
    double val=0;
    for(int x=-5;x<5;x++)for(int z=0;z<5;z++)val+=c[z*10]*obs(u[idx(x,5*j,z)]);
    re+=val*c[10*((j+5)%5)];im-=val*si[10*((j+5)%5)];
   }
   printf("%d %d %d %d %.17g %.17g %.17g\n",phase,a,b,n-1,re/500,im/500,peak);
  }
 }
}
