#define TRANSFER
#include "born.cpp"
#undef main
// reflection in the internal cycle reduces X to 3 real entries (0,1,2,2,1).
struct Triple{
 Field x,y,z;
 Triple(int n):x(n),y(n),z(n){}
 void prep(double h){
  for(auto f:{&x,&y,&z})f->lap(h);
  for(int i=2;i<x.n+2;i++){
   double m=.102*(x.l[i]+2*(y.l[i]+z.l[i]));
   x.l[i]=.49*x.l[i]+m;y.l[i]=.49*y.l[i]+m;z.l[i]=.49*z.l[i]+m;
  }
 }
 void finish(int t,double dt){
   for(auto f:{&x,&y,&z}){f->step(1,t,dt);f->done();}
 }
 void init(int i,double z0){
   x.a[i]=z0;y.a[i]=-.80901699437494745*z0;z.a[i]=.30901699437494745*z0;
 }
 double read(int i){return .4*(x.a[i]-1.618033988749895*y.a[i]+.618033988749895*z.a[i]);}
 void force(int i,double q,double f[3]){
   double a=x.a[i]+q,b=y.a[i]+q,c=z.a[i]+q;
   double u=(a-b)*(2+a+b)/16,v=(b-c)*(2+b+c)/16;
   f[0]=-(1+a)*2*u;f[1]=(1+b)*(u-v);f[2]=(1+c)*v;
 }
 void push(int i,double f[3]){
   x.l[i]+=f[0];y.l[i]+=f[1];z.l[i]+=f[2];
 }
};
#ifndef SERIES
int main(int argc,char**argv){
 int D=atoi(argv[1]);double h=atof(argv[2]),dt=h/4;
 int n=lround(4*D/h),end=lround((D+20)/dt),stride=lround(.1/dt),j=n*3/4+2;
 Field S(n),q(n);
 vector<Triple> rec;
 for(int k=0;k<5;k++)rec.emplace_back(n);
 for(int i=0;i<n;i++){
    S.a[i+2]=bump(i*h-2*D);
    for(int k=0;k<5;k++)rec[k].init(i+2,(k<3?.03:.015)*bump(i*h-3*D));
 }
 // Evolve U+W as a single nonlinear field, passing the external scalar only to local force.
 for(int t=0;t<=end;t++){
  if(t%stride==0)printf("%.1f %.14g %.14g %.14g %.14g %.14g\n",t*dt,rec[1].read(j)-rec[0].read(j),rec[2].read(j)-rec[0].read(j),rec[4].read(j)-rec[3].read(j),rec[0].read(j),rec[3].read(j));
  S.lap(h);q.lap(h);
  for(auto &f:rec)f.prep(h);
  for(int k=0;k<5;k++){
   auto &f=rec[k];double scale=(k==1||k==4?.0009:k==2?.000225:0.);
   for(int i=2;i<n+2;i++){
    double z[3];f.force(i,scale*q.a[i],z);f.push(i,z);
   }
   f.finish(t,dt);
  }
  for(int i=2;i<n+2;i++){
    S.l[i]=.49*S.l[i]-m1*S.a[i];
    q.l[i]-=.5*m1*S.a[i]*S.a[i];
  }
  for(auto f:{&S,&q}){f->step(1,t,dt);f->done();}
 }
}
#endif
