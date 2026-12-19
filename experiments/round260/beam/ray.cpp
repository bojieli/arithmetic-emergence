#include "radial.hpp"
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=.4*h,a=4*h;
 int edge=round(18/a);
 Source src(h,dt);
 double start=40,end=start+40/c;
 double angle=0,offset=0;
 for(int tick=0;tick*dt<end+.5*dt;tick++){
  src.prepare(tick);
  double t=tick*dt,ds=c*(min(end,t+.5*dt)-max(start,t-.5*dt));
  if(ds>0){
   double s=(t-start)*c,mean=0,sum=0;
   for(int i=-edge;i<=edge;i++)for(int j=-edge;j<=edge;j++){
    double x=16+i*a,y=j*a;
    double w=sq(env(hypot(i*a,y),6.));
    if(w==0)continue;
    double r=sqrt(x*x+y*y+sq(s-20))/h;
    int k=int(r);double f=r-k;
    mean+=w*((1-f)*src.grad[k]+f*src.grad[k+1])*(r>0?x/(r*h):0.);
    sum+=w;
   }
   double dtheta=g*g*a3/a2*m0*ds*mean/sum;
   angle+=dtheta;offset+=(40-s)*dtheta;
  }
  src.update();
 }
 printf("%.9g %.13g %.13g\n",h,angle,offset);
}
