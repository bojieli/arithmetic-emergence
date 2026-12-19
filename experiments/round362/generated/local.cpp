#include <vector>
#include <iostream>
#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
using V=vector<double>;
int main(int argc,char**argv){
 int N=atoi(argv[1]);double h=atof(argv[2]),a=atof(argv[3]);int n=N*25;
 int stop=lround(193/h),stride=lround(8/h);V u(2*n),tmp(2*n),acc(2*n),k(2*n);
 if(fread(u.data(),sizeof(double),2*n,stdin)!=size_t(2*n))return 2;
 int xp[25],xm[25],yp[25],ym[25];vector<int> tab(8*N);
 int st[]={1,4,5,6};
 for(int w=0;w<N;w++)for(int l=0;l<4;l++){
  tab[8*w+2*l]=25*((w+st[l])%N);
  tab[8*w+2*l+1]=25*((w+N-st[l])%N);
 }
 for(int i=0;i<25;i++){
  int x=i/5,z=i%5;xp[i]=5*((x+1)%5)+z;xm[i]=5*((x+4)%5)+z;
  yp[i]=5*x+(z+x)%5;ym[i]=5*x+(z+5-x)%5;
 }
 auto rhs=[&](const V&s){
  const double*q=s.data(),*p=q+n;double*d=k.data(),*v=d+n;
  for(int w=0;w<N;w++){
   int r=25*w;auto t=tab.data()+8*w;
   for(int j=0;j<25;j++){
    int b=r+j;
    double L=6.08*q[b]-q[r+xp[j]]-q[r+xm[j]]-q[r+yp[j]]-q[r+ym[j]]
      -.96*(q[t[0]+j]+q[t[1]+j])-.12*(q[t[2]+j]+q[t[3]+j])
      -.04*(q[t[4]+j]+q[t[5]+j])+.08*(q[t[6]+j]+q[t[7]+j]);
    double c=exp(a*tanh(q[b]));d[b]=c*p[b];v[b]=-c*L;
   }
  }
 };
 for(int step=0;step<=stop;step++){
  double y=u[atoi(argv[4])]-u[atoi(argv[5])];fwrite(&y,sizeof(double),1,stdout);
  if(step==stop)break;
  rhs(u);for(int j=0;j<2*n;j++){acc[j]=k[j];tmp[j]=u[j]+.5*h*k[j];}
  rhs(tmp);for(int j=0;j<2*n;j++){acc[j]+=2*k[j];tmp[j]=u[j]+.5*h*k[j];}
  rhs(tmp);for(int j=0;j<2*n;j++){acc[j]+=2*k[j];tmp[j]=u[j]+h*k[j];}
  rhs(tmp);for(int j=0;j<2*n;j++)u[j]+=(h/6)*(acc[j]+k[j]);
 }
}
