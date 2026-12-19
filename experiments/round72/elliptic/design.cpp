#define main unused_modes_main
#include "modes.cpp"
#undef main
#include <string>
#include <cstdio>
double ellipticRatio=1.;
struct Profile{double S=1,D=0,V=0,ls=1,pilot=1;};
Profile transverse_shape(double width){
 Profile P;
 for(int index:{0,1}){
  int n=200;double scale=index?1./ellipticRatio:ellipticRatio;
  double*logs=n==M?lx:ly;
  vector<double> g(n);
  for(int j=0;j<n;j++){
   double x=.2*min(j,n-j);
   g[j]=width?exp(-.05*x*x/(1.01*width*width*scale*scale)):exp(logs[j]);
  }
  double S=0,T=0,R=0,U=0,L=0,U2=0,L2=0;
  for(int i=0;i<n;i++){
   double h=g[i],f=.2*log(h);
   for(int k:{-5,-1,1,5})f+=(abs(k)==1?.25:1.)*(g[wrap(i+k,n)]/h-1);
   double t=1.,c=n==M?cell(i)*cell(i):1;
   S+=h*h;T+=h*h*f;R+=h*h*f*f;
   U+=t*h;L+=t*t;U2+=c*t*h;L2+=c*t*t;
  }
  P.S*=S;P.D+=T/S;P.V+=max(0.,R/S-(T/S)*(T/S));P.ls*=U/L;P.pilot*=U2/L2;
 }
 return P;
}
struct Observation{double E,v;};
double amplitude;
Observation observe(double A,double speed,Profile B){
 double gamma=1/sqrt(1-speed*speed/1.01);
 double u[2][M]={};
 for(int j=0;j<2;j++)for(int w=-165;w<=165;w++){
  double t=-.2*j,x=.2*w,Q=gamma*(x-speed*t);
  u[j][wrap(w)]=A*exp(-.05*Q*Q/1.01)*osc(gamma*(t-speed*x/1.01));
 }
 double E[2]={},center[2];
 for(int j=0;j<2;j++){
  double cs=0,sn=0;
  for(int w=0;w<M;w++){
   double y=u[j][w],z=B.D+.1*log(max(1.e-100,y*y));
   double f=(z-1)*y,e=(1.1-z)*y*y;
   for(int k:{-5,-1,1,5}){
    double d=u[j][wrap(w+k)]-y,b=abs(k)==1?.25:1.;
    f+=d*b;e+=.5*b*d*d;
   }
   double vel=(u[0][w]-u[1][w])/.2+(j?-.1:.1)*f;
   e+=vel*vel+.01*y*y*B.V;
   E[j]+=e;
   cs+=cos(2*pi*w/M)*e;sn+=sin(2*pi*w/M)*e;
  }
  center[j]=M*atan2(sn,cs)/(2*pi);
 }
 int j0=floor(center[0]);
 amplitude=0;
 for(int j=-1;j<=2;j++)amplitude+=cubic(j,center[0]-j0)*u[0][wrap(j0+j)];
 return {.02*B.S*E[0],center[0]-center[1]};
}
struct Pair{double a,s;};
Pair inverse(Observation target,Profile p){
 double a=1,s=target.v;
 for(int it=0;it<20;it++){
  auto r=observe(a,s,p);
  if(abs(r.E/target.E-1)<2e-12&&abs(r.v-target.v)<2e-12)return {a,s};
  double h=1.e-5;
  auto u=observe(a+h,s,p),v=observe(a,s+h,p);
  double det=(u.E-r.E)*(v.v-r.v)-(v.E-r.E)*(u.v-r.v);
  a+=h*((target.E-r.E)*(v.v-r.v)-(target.v-r.v)*(v.E-r.E))/det;
  s+=h*((target.v-r.v)*(u.E-r.E)-(target.E-r.E)*(u.v-r.v))/det;
  assert(a>.4&&a<2&&s>0&&s<.7);
 }
 abort();
}
double rounded(double x){char t[80];snprintf(t,80,"%.8g",x);return atof(t);}

array<double,3> measurements(array<double,3> p){
 auto o=observe(p[1],p[2],transverse_shape(p[0]));
 return {o.E,o.v,amplitude};
}
int main(){
 
 cout<<setprecision(17);
 int id;double e,v,b;
 for(int group:{0,1}){
  ellipticRatio=1;
  double speed=group?.40:.27;
  auto circular=measurements({1.,1.,speed});
  e=circular[0];v=circular[1];b=circular[2];
  cout<<4*group<<" 1 1 1 "<<speed<<" 0 "<<e<<" "<<v<<" "<<b<<endl;
  ellipticRatio=1.25;

  array<double,3> obs{e,v,b},u{1.,b,v};
  for(int it=0;it<20;it++){
   auto pred=measurements(u);
   double J[3][4],err=0;
   for(int i=0;i<3;i++)err=max(err,abs(pred[i]/obs[i]-1.));
   if(err<1e-11){for(int j:{1,2,3}){
     double x=ellipticRatio*u[0],y=u[0]/ellipticRatio;
     if(j>1)swap(x,y);
     cout<<4*group+j<<" "<<x<<" "<<y<<" "<<u[1]<<" "<<u[2]<<" "<<int(j==3)<<" "<<e<<" "<<v<<" "<<b<<endl;
    }break;}
   assert(it<19);
   double h=1.e-5;
   for(int i=0;i<3;i++){
     auto w=u;w[i]+=h;
     auto q=measurements(w);
     for(int j=0;j<3;j++)J[j][i]=(q[j]-pred[j])/h;
     J[i][3]=obs[i]-pred[i];
   }
   for(int i=0;i<3;i++){
     int j=i;
     for(int k=i+1;k<3;k++)if(abs(J[k][i])>abs(J[j][i]))j=k;
     swap(J[j],J[i]);double t=J[i][i];assert(abs(t)>1.e-9);
     for(int k=0;k<4;k++)J[i][k]/=t;
     for(int j=0;j<3;j++)if(j!=i){
      t=J[j][i];for(int k=i;k<4;k++)J[j][k]-=t*J[i][k];
     }
   }
   for(int i=0;i<3;i++)u[i]+=J[i][3];
  }
 }
}
