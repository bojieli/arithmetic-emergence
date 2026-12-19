#define CPU
#define main simulation
#include "move.cu"
#undef main
#include <cassert>
int main(){
 int nr=12,nz=81,N=125*nr*nz;
 vector<double> a(N),s(N),p(N),q(N),d(125,c2),b(N);
 for(int k=0;k<125;k++)for(int j=0;j<5;j++)idx[5*k+j]=(125+k+(j%2?1:-1)*((j+1)/2))%125;
 for(int i=0;i<N;i++){s[i]=.02*sin(.3*i);a[i]=s[i]+.01*cos(.7*i);}
 auto advance=[&](vector<double>&y,double radius){
 step(a.data(),y.data(),d.data(),nr,nz,1,1./12,1.,.1,true,false,s.data(),radius,1.,1.,20);};
 step(a.data(),b.data(),d.data(),nr,nz,1,1./12,1.,.1,true,false,nullptr,0,1.,1.,20);advance(p,12);advance(q,-12);
 double err=0,change=0;
 for(int i=0;i<N;i++)if(abs(i%nz-50)<20){
  int j=i+2*(50-i%nz);
  err=max({err,abs((p[i]-b[i])+(p[j]-b[j])),abs((q[i]-b[i])-(q[j]-b[j]))});
  change=max(change,abs(p[i]-b[i]));
 }
 printf("parity residual %.12g, change %.12g\n",err,change);
 assert(err<1e-14 && change>1e-9);
}
