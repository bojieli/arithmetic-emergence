#include "common.hpp"
struct Band{double l;Z amp;};
int main(int argc,char**argv){
 L=atoi(argv[1]);M=atoi(argv[2]);N=2*M+1;
 vector<Band> table(N*N*5);
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int b=0;b<5;b++){
  double t,re,im,wt;if(!(cin>>t>>re>>im>>wt))abort();
  double x=dt*q(i),y=dt*q(j);
  double l=disp(x)+disp(y)+k*(2*cos(x)+2*cos(y)-t);
  table[(i*N+j)*5+b]={l,Z(re,im)};
 }
 double s=.40,mu=.75;
 if(argc>3){s=atof(argv[3]);mu=atof(argv[4]);}
 V X(N);
 for(int i=0;i<N;i++)X[i]=polar(exp(-.25*sq(q(i)/s)),30*hypot(mu,c*q(i)));
 const int T=321;
 struct Slice{Z a{},b{},f{};};
 vector<Slice> slices(N*T);
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int z=0;z<N;z++)for(int bt=0;bt<5;bt++){
  auto x=table[(i*N+j)*5+bt];double l=x.l+disp(q(z)*dt);
  auto m=map4(l);
  double a=1,b=0,h=0,d=1;
  for(int j=0;j<4;j++){
   double y=dt*sq(g[j])*l/sq(e),f=dt/(g[j]*g[(j+1)%4]);
   h-=y*a;d-=y*b;a+=f*h;b+=f*d;
  }
  double c=(a+d),t=.5*dt*l/sq(e);
  double p=1,v=0,P=a+b*t,V=b;
  Z F=X[i]*X[j],U=F*x.amp;
  for(int n=0;n<T;n++){
   Slice& w=slices[z*T+n];
   w.a+=p*U;w.b+=v*U;if(bt==4)w.f+=F*(p+v*m.initial_p);
   double A=c*P-p,B=c*V-v;p=P;v=V;P=A;V=B;
  }
 }
 for(double alpha:{0.,.54,.90,1.20})for(double wave:{0.,.05,.10,.15,.20,.25,.30,.35}){
  double om=hypot(mass,c*wave),vel=c2*wave/om;
  bool predictive=argc>5;
  if(predictive&&alpha!=.90)continue;
  double v0=c2*wave/.90,x0=predict(wave,s,mu,.90);
  for(int t=0;t<T;t++){
   Z value{};
   double point=(predictive?x0+v0*.1*t:vel*(.1*t-30))/dt,pos=floor(point),frac=point-pos;
   for(int z=0;z<N;z++){
    double p=q(z),phase=30*hypot(mu,c*p),linear=30*(vel-c2*wave/hypot(mu,c*wave));
    auto a=slices[z*T+t];
    value+=polar(exp(-.25*sq((p-wave)/s)),phase+linear*p+pos*dt*p)*
       ((1-frac)+polar(frac,dt*p))*(alpha?(a.a-I*alpha*a.b):a.f);
   }
   cout<<setprecision(16)<<alpha<<" "<<wave<<" "<<t*.1<<" "<<abs(value)<<" "<<arg(value)<<" "<<(predictive?sqrt(1-sq(v0/c)):mass/om)<<endl;
  }
 }
}
