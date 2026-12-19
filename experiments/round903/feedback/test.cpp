#define CPU
#define main production_main
#include "move.cu"
#undef main
#include <cassert>
int main(){
 int nr=12,nz=81,N=125*nr*nz;
 vector<double> a(N),b(N),s(N),p(N),q(N),d(125,c2),u(N),v(N);
 for(int k=0;k<125;k++)for(int j=0;j<5;j++)idx[5*k+j]=(125+k+(j%2?1:-1)*((j+1)/2))%125;
 for(int i=0;i<N;i++) a[i]=i%nz>45?.02*sin(.3*i):0;
 split(a.data(),b.data(),s.data(),p.data(),nr,nz);assert(a==s);
 auto advance=[&](vector<double>&x,vector<double>&y,double *src,double radius){
 step(x.data(),y.data(),d.data(),nr,nz,1,1./12,1.,.1,true,false,src,radius,1.,1.,20);};
 advance(a,b,s.data(),80);advance(s,p,nullptr,0);assert(b==p);
 for(int i=0;i<N;i++){u[i]=.01*cos(.7*i);a[i]+=u[i];}
 fill(b.begin(),b.end(),0);
 advance(a,b,s.data(),-10);advance(a,q,nullptr,0);assert(b==q);
 fill(b.begin(),b.end(),0);
 advance(a,b,s.data(),80);advance(u,v,nullptr,0);
 double err=0,change=0;
 for(int i=0;i<N;i++){err=max(err,abs(b[i]-p[i]-v[i]));change=max(change,abs(b[i]-q[i]));}
 printf("zero mask and source only exact, split residual %.12g, change %.12g\n",err,change);
 assert(err<1e-14 && change>1e-9);
}
