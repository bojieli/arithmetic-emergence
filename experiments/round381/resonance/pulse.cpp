#include <cstdio>
#include <cmath>
#include <cassert>
constexpr int N=640,n=N*25;
double q[n],p[n],f[n],v[n];
void step(double dt){
 for(int i=0;i<n;i++) f[i]=q[i]+.5*q[i]*q[i];
 for(int x=0;x<5;x++)for(int z=0;z<5;z++){
  int i=(5*x+z)*N;
  auto F=f+i;auto Q=q+i;
  auto xpos=f+((x+1)%5*5+z)*N;auto xneg=f+((x+4)%5*5+z)*N;
  auto ypos=f+(5*x+(z+x)%5)*N;auto yneg=f+(5*x+(z+5-x)%5)*N;
  for(int j=0;j<N;j++){
    double off=xpos[j]+xneg[j]+ypos[j]+yneg[j];
    auto pair=[&](int d){return F[(j+d)%N]+F[(j+N-d)%N];};
    double M=(6*F[j]-off-(73920*pair(1)+13860*pair(4)-9240*pair(6)-2464*pair(9)+2016*pair(11)+264*pair(14)-231*pair(16))/78125)/8;
    double a=Q[(j+5)%N]+Q[(j+N-5)%N],b=Q[(j+10)%N]+Q[(j+N-10)%N];
    double G=(2*Q[j]-a)/25+(6*Q[j]-4*a+b)/300;
    v[i+j]=-(1+Q[j])*M-G;
  }
 }
}
int main(int argc,char**argv){
 int stepN=atoi(argv[1]);
 assert(fread(q,8,n,stdin)==n);assert(fread(p,8,n,stdin)==n);
 for(int it=0;it<=160*stepN;it++){
  step(1./stepN);
  if(it)for(int i=0;i<n;i++)p[i]+=.5/stepN*v[i];
  if(it%(10*stepN)==0&&(it==0||it>=80*stepN)){fwrite(q,8,n,stdout);fwrite(p,8,n,stdout);}
  for(int i=0;i<n;i++){p[i]+=.5/stepN*v[i];q[i]+=p[i]/stepN;}
 }
}
