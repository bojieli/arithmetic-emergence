#include "common.hpp"
#include <cassert>
struct Band{double l;Z amp;double wt;};
double center(const V& U,const V& P){
 Z m{};
 for(int i=0;i<N*N;i++)for(int j=0;j<N-1;j++){
  int ix=i*N+j;
  m+=.5*I*(conj(U[ix+1])*P[ix]-conj(P[ix+1])*U[ix]);
 }
 return arg(m)*L/(2*pi);
}
int main(int argc,char**argv){
 L=atoi(argv[1]);M=atoi(argv[2]);N=2*M+1;
 vector<Band> table(N*N*5);
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int b=0;b<5;b++){
  double t,re,im,wt;if(!(cin>>t>>re>>im>>wt))abort();
  double x=dt*q(i),y=dt*q(j);
  double l=disp(x)+disp(y)+k*(2*cos(x)+2*cos(y)-t);
  table[(i*N+j)*5+b]={l,Z(re,im),wt};
 }
 double s,mu,alpha,wave;
 double sx,mx;while(cin>>wave>>s>>mu>>alpha>>sx>>mx){
  V X(N),A(N);
  double om=hypot(mass,c*wave),vel=c2*wave/om;
  for(int i=0;i<N;i++){
   double p=q(i),phase=30*hypot(mu,c*p),linear=30*(vel-c2*wave/hypot(mu,c*wave));
   X[i]=polar(exp(-.25*sq(p/sx)),30*hypot(mx,c*p));
   A[i]=polar(exp(-.25*sq((p-wave)/s)),phase+linear*p);
  }
  double totU=0,totP=0,totQ=0,projU=0,projP=0;
  V U(N*N*N),P(U.size()),U0(U.size()),P0(U.size());
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int z=0;z<N;z++){
   int ix=(i*N+j)*N+z;
   for(int b=(alpha?0:4);b<5;b++){
    auto a=table[(i*N+j)*5+b];
    auto m=map4(a.l+disp(dt*q(z)));
    Z init=X[i]*X[j]*A[z]/(alpha?Z(1,0):a.amp);
    Z p0=alpha?-I*alpha:m.initial_p;
    Z u=init*(m.u+m.p*p0),p=init*(m.v+m.d*p0);
    double charge=-imag(conj(u)*p);
    assert(abs(charge+norm(init)*imag(p0))<1e-10*norm(init));
    if(!alpha)assert(abs(u-init*m.phase)<1e-10*abs(init));
    U0[ix]+=init*a.amp;P0[ix]+=p0*init*a.amp;U[ix]+=u*a.amp;P[ix]+=p*a.amp;
    totU+=a.wt*norm(u);totP+=a.wt*norm(p);totQ+=a.wt*charge;
   }
   projU+=norm(U[ix]);projP+=norm(P[ix]);
  }
  assert(totU>projU&&totP>projP);
  double u0=0,p0=0,Q=0,neg=0;
  double weight=sq(.125/L)*(.025/L);
  V u,p;
  radius=163;
  int origin=argc>3?lround(center(U,P)/dt):0;
  if(argc>4)origin=lround((predict(wave,s,mu,.90)+30*c2*wave/.90)/dt);
  measure(U,5,1,origin,&u);measure(P,5,1,origin,&p);
  int m=0;double ub=0,pb=0;
  for(int i=-32;i<=32;i++)for(int j=-32;j<=32;j++){
   int t=163*163-25*(i*i+j*j);
   if(t<0)continue;
   int zlim=int(sqrt(t));
   for(int z=-zlim;z<=zlim;z++,m++){
    if(t-z*z>=163*163-157*157){
     u0+=weight*norm(u[m]);p0+=weight*norm(p[m]);
     double val=-weight*imag(conj(u[m])*p[m]);
     Q+=val;neg+=max(0.,-val);
    }else{
     ub+=weight*norm(u[m]);pb+=weight*norm(p[m]);
    }
   }
  }
  assert(m==(int)u.size());
  double ru=totU-projU,rp=totP-projP;
  double loss=sqrt(ru*rp)+sqrt((ub+ru)*(pb+rp));
  cout<<setprecision(13)<<L<<" "<<M<<" "<<wave<<" "<<s<<" "<<mu<<" "<<alpha<<" "<<u0/totU<<" "<<(u0+ub+ru)/totU<<" "<<(Q-loss)/totQ<<" "<<(Q+loss)/totQ<<" "<<neg/totQ<<" "<<ru/totU<<" "<<rp/totP<<" "<<center(U0,P0)<<" "<<center(U,P)<<" "<<-vel*30<<" "<<origin*dt<<endl;
 }
}
