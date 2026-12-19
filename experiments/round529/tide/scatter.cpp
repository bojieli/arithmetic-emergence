#include <vector>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
using namespace std;
inline void force(double *x,double *g){
 double b[25];for(int j=0;j<25;j++)b[j]=x[j]*x[j];
 for(int j=0;j<25;j++){
  int a=j/5,z=j%5;
  g[j]=x[j]*(4*b[j]-b[(j+5)%25]-b[(j+20)%25]-b[5*a+(z+a)%5]-b[5*a+(z+5-a)%5])/16;
 }
}
int main(int argc,char** argv){
 double h=2,dt=.05,scale=atof(argv[1]),mass=atof(argv[2]);
 int N=580,L=(N+2)*25,nt=22000,band=60*25;
 vector<double> now(L),old(L),incoming(N+2),a(band),b(band),wave(band),corr(band);
 if(fread(now.data(),8,L,stdin)!=L||fread(old.data(),8,L,stdin)!=L)return 1;
 if(fread(b.data(),8,band,stdin)!=band)return 2;
 for(int n=0;n<=nt;n++){
  if(n%20==0){
   a=b;
   if(n<nt&&fread(b.data(),8,band,stdin)!=band)return 3;
   double y[5];for(int j=0;j<5;j++)y[j]=(1.5*now[25+j]-.3*now[50+j]+now[75+j]/30)/h+a[j];
   fwrite(y,8,5,stdout);
  }
  if(fread(incoming.data(),8,N+2,stdin)!=N+2)return 4;
  for(int i=1;i<N;i++){
   double r=i*h,x[25],v[25],g[25],c[25]={};int k=25*i;
   for(int j=0;j<25;j++)x[j]=now[k+j]/r+scale+incoming[i];
   if(i<60){
    double f=(n%20)*dt;
    for(int j=0;j<25;j++){
      double y=(1-f)*a[k+j]+f*b[k+j];
      v[j]=scale+incoming[i]+y-mass/max(r,12.);
      x[j]+=y;
    }force(v,c);
   }
   force(x,g);
   for(int j=0;j<25;j++){
    int q=k+j;
    double l=i>1?now[q-50]:-now[q];
    double acc=(-l-now[q+50]+16*(now[q-25]+now[q+25])-30*now[q])/(12*h*h)-r*(g[j]-c[j]);
    old[q]=n?2*now[q]-old[q]+dt*dt*acc:now[q]+dt*old[q]+.5*dt*dt*acc;
   }
  }
  swap(now,old);
 }
}
