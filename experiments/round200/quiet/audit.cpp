#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdint>
#include <cassert>
#include <array>
using namespace std;
constexpr double scale=.00032,tau=6.283185307179586;
using vec=array<double,265>;using coeff=array<double,16>;
double grid[33][16][325],raw[1150][265],eta[1150][265],eps[1150][53];
int index1[265],n;
double dot(const vec&a,const vec&b){double x=0,y=0,z=0,w=0;int l=0;for(;l+3<n;l+=4){x+=a[l]*b[l];y+=a[l+1]*b[l+1];z+=a[l+2]*b[l+2];w+=a[l+3]*b[l+3];}double v=(x+y)+(z+w);for(;l<n;l++)v+=a[l]*b[l];return v;}
void axpy(vec&a,double x,const vec&b){for(int l=0;l<n;l++)a[l]+=x*b[l];}
struct Interp{
 int off;double w[4]{},d[4]{};
 Interp(double shift,int size){
  off=clamp(int(floor(shift))-1,0,size-4);
  for(int k=0;k<4;k++){
   double f=1,p=0;
   for(int j=0;j<4;j++)if(k!=j){
    double h=(shift-off-j)/(k-j);
    p=p*h+f/(k-j);f*=h;
   }
   w[k]=f;d[k]=p;
  }
 }
 double apply(int i,int l,bool diff=false)const{
  double a=0;for(int k=0;k<4;k++)a+=(diff?d[k]*100:w[k])*grid[off+k][i][l];return a;
 }
};
struct QR{
 vec Q[16];coeff R[16];double cond;
 void create(int t,const Interp& p,bool refined=false){
  double minr=1e100,maxr=0;
  for(int i=0;i<16;i++){
   auto &v=Q[i];for(int l=0;l<n;l++)v[l]=p.apply(i,index1[l]+5*t);
   for(int j=0;j<i;j++)R[j][i]=0;
   for(int k=0;k<=(int)refined;k++)for(int j=0;j<i;j++){
    double a=dot(v,Q[j]);R[j][i]+=a;axpy(v,-a,Q[j]);
   }
   double h=sqrt(dot(v,v));assert(h>1e-18);R[i][i]=h;
   minr=min(h,minr);maxr=max(h,maxr);
   for(int l=0;l<n;l++)v[l]/=h;
  }
  cond=maxr/minr;
 }
 double proj(const vec&v)const{
  double x=0;for(auto &q:Q){double a=dot(v,q);x+=a*a;}return x;
 }
 coeff solve(vec &y)const{
  coeff x{};
  for(int i=0;i<16;i++){x[i]=dot(y,Q[i]);axpy(y,-x[i],Q[i]);}
  for(int i=15;i>=0;i--){
   for(int j=i+1;j<16;j++)x[i]-=R[i][j]*x[j];
   x[i]/=R[i][i];
  }return x;
 }
 vec map(coeff v)const{
  vec w{};
  for(int i=0;i<16;i++){
   for(int j=0;j<i;j++)v[i]-=R[j][i]*v[j];
   v[i]/=R[i][i];axpy(w,v[i],Q[i]);
  }
  return w;
 }
};
QR bank[5][31],local;
double magnitude(const coeff &x,coeff& grad){
 if(min({x[0],x[1],x[8],x[9]})<=.2)return -1;
 double a=sqrt(x[0]*x[1]),b=sqrt(x[8]*x[9]),re=0,im=0;
 for(int i:{2,4,6,10,12,14}){re+=x[i];im+=x[i+1];}
 double m=sqrt(max(0.,2+(re*re+im*im-a*a-b*b)/(a*b)));
 if(m>0){
  for(int i:{2,4,6,10,12,14}){grad[i]=re/(a*b*m);grad[i+1]=im/(a*b*m);}
  for(int i:{0,1,8,9}){
   double c=i<8?a:b;
   grad[i]=(-2*c*c/(a*b)-(m*m-2))/(4*m*x[i]);
  }
 }
 return m;
}
void trial(int mask,int id,int caseid,FILE *out,FILE *forecasts){
 vec y{},noise{};
 for(int l=0;l<n;l++){
  int j=index1[l],s=j/5;
  double v=raw[id][j];
  if(caseid>0&&caseid<=6)v+=eta[id][j]*pow(10.,caseid-12);
  if(caseid>=7){
   const double h[]={.0001,.001,.01,.05,.001,.01,.05};
   double delta=h[caseid-7]*(caseid>=11?1:eps[id][s]);
   Interp interp(s+5*delta,53);v=0;
   for(int k=0;k<4;k++)v+=interp.w[k]*raw[id][5*(interp.off+k)+j%5];
  }
  y[l]=v/scale;noise[l]=eta[id][j]/scale;
 }
 double best=-1;int time=-1,base=-1;
 for(int t=0;t<5;t++)for(int k=0;k<31;k++){
  double val=bank[t][k].proj(y);
  if(val>best){best=val;time=t;base=k+1;}
 }
 double s=base;vec d{},perp{},err{};coeff x{};
 for(int iter=0;iter<=5;iter++){
  Interp p(s,33);local.create(time,p,iter==5);
  err=y;x=local.solve(err);
  for(int l=0;l<n;l++){
   double v=0;for(int i=0;i<16;i++)v+=x[i]*p.apply(i,index1[l]+5*time,true);d[l]=v;
  }
  perp=d;local.solve(perp);
  if(iter<5){
   double h=dot(err,perp)/max(1e-40,dot(perp,perp));
   s=clamp(s+100*h,base-.99,base+.99);
  }
 }
 coeff g{};double mag=magnitude(x,g),ns=0,nm=0,ds=0,dm=0,ks=0;
 if(caseid==0){
  double q=dot(perp,perp);
  vec w=local.map(g);ks=sqrt(dot(w,w))/scale;
  axpy(w,-dot(w,d)/q,perp);
  ns=1/sqrt(q)/scale;nm=sqrt(dot(w,w))/scale;
  ds=dot(perp,noise)/q;dm=dot(w,noise);
  Interp p(s,33);
  for(int j=265;j<305;j++){
   double v=0;for(int i=0;i<16;i++)v+=x[i]*p.apply(i,j+time*5);
   v*=scale;fwrite(&v,8,1,forecasts);
  }
 }
 double vals[]={double(mask),double(id),double(caseid),double(time),(s-16)/100,mag,ns,nm,ds,dm,ks,local.cond,sqrt(dot(err,err)),min({x[0],x[1],x[8],x[9]})};
 fwrite(vals,8,14,out);
}
uint64_t seed=200035;
double uni(){
 uint64_t z=(seed+=0x9e3779b97f4a7c15ULL);
 z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;
 return ((z^(z>>31))>>11)*0x1p-53;
}
int main(){
 FILE*f=fopen("bank.bin","rb");assert(fread(grid,sizeof(grid),1,f)==1);fclose(f);
 f=fopen("obs.bin","rb");assert(fread(raw,sizeof(raw),1,f)==1);fclose(f);
 for(auto &u:eta)for(auto&x:u)x=sqrt(-2*log(1-uni()))*cos(tau*uni());
 for(auto &u:eps)for(auto&x:u)x=2*uni()-1;
 auto out=fopen("output.bin","wb"),fc=fopen("forecast.bin","wb");
 for(int mask:{31,14,12,17,4,16}){
  n=0;for(int j=0;j<265;j++)if((mask>>(j%5))&1)index1[n++]=j;
  for(int t=0;t<5;t++)for(int k=0;k<31;k++)bank[t][k].create(t,Interp(k+1,33),true);
  for(int c=0;c<=((mask==31||mask==4)?13:6);c++)for(int id=0;id<1150;id++)trial(mask,id,c,out,fc);
  printf("%d\n",mask);fflush(stdout);
 }
 fclose(out);fclose(fc);return 0;
}
