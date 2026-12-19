#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <vector>
using namespace std;
constexpr int N=10*50*2*5;
constexpr double diag=1.0004/(12+8./75),K=.25+25*diag/9,ax=1-37*diag/9,dt=.19671567867310397,A=84.7944954564049;
int idx(int x,int y,int w,int z){
 return ((((w+10)%2)*10+(x+20)%10)*50+(y+50)%50)*5+(z+500)%5;
}
int main(){
 double C[50],S[50];
 for(int i=0;i<50;i++){C[i]=cos(2*acos(-1.)*i/50);S[i]=sin(2*acos(-1.)*i/50);}
 vector<array<int,20>> edges(N);
 vector<double> u(N),p(N),write(N);
 for(int q:{0,1,2,4}){
  for(int i=0;i<N;i++){
    int w=i/2500,x=i/250%10,y=i/5%50,z=i%5,k=0;
    for(int r:{-1,1}){
      for(int j:{1,5}){
       edges[i][k++]=idx(x+j*r,y,w,z);
       edges[i][k++]=idx(x,y+j*r,w,z+r*j*q*x);
       edges[i][k++]=idx(x,y,w+j*r,z);
      }
    }
    for(int dx:{-5,5})for(int dy:{-5,5})for(int dw:{-5,5})edges[i][k++]=idx(x+dx,y+dy,w+dw,z);
  }
  for(int a=-1;a<=4;a++)for(int b=-1;b<=4;b++){
   for(int i=0;i<N;i++){
     int w=i/2500,x=i/250%10,y=i/5%50,z=i%5;
     double sign=((x+y+w)&1)?-1.:1.;
     p[i]=sign*A;
     u[i]=p[i]+(b<0?0:.01*C[10*((z+2000-b*y)%5)]);
     write[i]=a<0?0:.01*C[2*((5*a*x+y)%25)]*sign;
   }
   for(int t=0;t<256;t++){
      if(t==2)for(int i=0;i<N;i++)u[i]+=write[i];
      for(int i=0;i<N;i++){
        double s=u[i],d=0;
        for(int j=0;j<20;j++)d+=(j>=12?diag:(j%6<3?K:ax))*(u[edges[i][j]]-s);
        p[i]=2*s-p[i]+dt*dt*(d+s*(.1*log(max(s*s,1e-100))-1));
      }
      u.swap(p);
      for(int w:{0,1}){
       double re=0,im=0,v=0;
       for(int z=0;z<5;z++)v+=u[idx(0,0,w,z)];
       for(int j=-5;j<5;j++){
         double val=0;
         for(int x=0;x<10;x++)for(int z=0;z<5;z++)val+=C[z*10]*u[idx(x,5*j,w,z)];
         re+=val*C[10*((j+5)%5)];im-=val*S[10*((j+5)%5)];
       }
       printf("%.17g %.17g %.17g\n",re/500,im/500,v/5);
      }
   }
  }
 }
}
