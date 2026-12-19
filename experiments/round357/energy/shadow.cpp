#define SHADOW
#include "energy.cpp"
pair<double,double> energy(Model&m,const V&a,double g){
 V y=a;m.apply(y,2);V z=y;m.apply(z,2);
 V w=a;
 double k=0,u=0,d1=0,d2=0,Q=charge(a);
 for(int i=0;i<N;i++){
  double r=norm(a[i]),v=-g*r/(1+r*.25),v2=-g/pow(1+r*.25,2);
  w[i]*=v;
  double dr=2*imag(conj(a[i])*y[i]),ddr=2*(norm(y[i])-real(conj(a[i])*z[i]));
  d1+=v2*dr*dr+v*ddr;
  d2-=2*v*v*real(conj(a[i])*y[i]);
  k+=real(conj(a[i])*y[i]);u-=4*g*(r-4*log1p(.25*r));
 }
 V b=w;m.apply(b,2);
 for(int i=0;i<N;i++)d2+=2*real(conj(w[i])*b[i]);
 return {(k+u)/Q,(d1/12-d2/24)/Q};
}
int main(int argc,char**argv){
 Model p(L,argv[1]),m(L,argv[2]);int d=atoi(argv[3]);
 cout<<setprecision(12);
 for(int seed:{35701,35702}){
  mt19937_64 rng(seed);normal_distribution<double> dist;V a(N);
  for(auto &z:a){double x=dist(rng),y=dist(rng);z=C(x,y);}
  p.apply(a,2);normQ(a);
  auto init=energy(m,a,.5);
  double e=0,h=0;
  for(int i=1;i<=160;i++){
   for(int j=0;j<d;j++)m.step(a,.5/d,1);
   if(i%8==0){
    auto y=energy(m,a,.5);
    e=max(e,abs(y.first-init.first));
    h=max(h,abs(y.first-init.first+(y.second-init.second)/d/d));
   }
  }
  cout<<seed<<' '<<d<<' '<<init.first<<' '<<init.second<<' '<<e<<' '<<h<<endl;
 }
}
