#include "modes.hpp"
Z deriv(double l){
 double a=1,b=0,c=0,d=1,A=0,B=0,C=0,D=0;
 for(double w:drive){
  double u=w-.04*l;
  double z=u*A-.04*a-C,y=u*B-.04*b-D;
  C=A;D=B;A=z;B=y;
  double v=u*a-c,t=u*b-d;
  c=a;d=b;a=v;b=t;
 }
 double x=(a+d)/2,y=(A+D)/2,s=sqrt(1-x*x);
 Z rat=Z(x-a,-s)/b;
 return (Z(y-A,x*y/s)-B*rat)/b;
}
int main(){
 cout<<setprecision(17);
 for(int count:{2048,8192})for(int kind:{0,2})for(int r:{1,2,-1,-2}){
  array<F,4> sums{};
  for(int i=0;i<count;i++){
   double t=tau*i/count;
   Phase p(r,t,kind);
   Spectrum f=p.eig();
   double X=-.22*r*sin(t),Y=kind==2?0.:.22*r*cos(t);
   double l5=10*(sin(5*p.x)*X+sin(5*p.y)*Y);
   M diff{};
   for(int a=0;a<5;a++){
    V h=f.v[a],w{};
    for(int j=0;j<5;j++)
     w[j]=2*Y*sin(p.y+r*tau*j/5)*h[j]-Z(0,X)*(p.fw*h[(j+1)%5]-p.bw*h[(j+4)%5]);
    for(int b=0;b<5;b++)diff[b][a]=inner(f.v[b],w);
   }
   for(int s=0;s<4;s++){
    int n=1<<s;double k=K/(n*n),far=1+K-k;
    F theta{};V z{};
    for(int j=0;j<5;j++){
     Wave a(f.val[j],p.L5,n);
     theta[j]=a.theta;z[j]=a.ratio;
    }
    for(int a=0;a<5;a++){
     double total=0.;
     Z zprime=deriv(k*f.val[a]+far*p.L5)*(k*real(diff[a][a])+far*l5);
     for(int b=0;b<5;b++)for(int sign:{1,-1}){
      if(b==a&&sign==1)continue;
      Z zb=sign==1?z[b]:conj(z[b]);
      Z num=b==a?zprime:(z[a]-conj(zb))*diff[b][a]/(f.val[a]-f.val[b]);
      Z Q=num/(zb-conj(zb));
      total+=imag(zb)/imag(z[a])*norm(Q)/tan(.5*(sign*theta[b]-theta[a]));
     }
     sums[s][a]+=total*tau*tau/(2*count);
    }
   }
  }
  for(int s=0;s<4;s++)for(int a=0;a<5;a++)cout<<count<<" "<<kind<<" "<<r<<" "<<(1<<s)<<" "<<a<<" "<<sums[s][a]<<"\n";
 }
}
