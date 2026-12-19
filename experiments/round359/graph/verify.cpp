#define CHECK
#include "main.cpp"
int main(){
 cout<<setprecision(10);
 for(int L:{10,20,30})for(int D=2;D<=(L==10?5:4);D++){
  int N=1;for(int i=0;i<D;i++)N*=L;
  M m(D,L,N,8);V x(N);
  mt19937_64 rng(359);normal_distribution<double> gen;
  for(C&z:x){double a=gen(rng),b=gen(rng);z={a,b};}
  V b=x;m.project(b);V y=b;
  for(int i=0;i<N;i++){y[i]*=m.spectralY[i];b[i]*=polar(1.,-m.theta[i]/8);}
  m.project(y,true);m.project(b,true);
  V a=x;m.apply(a);double err=0,v=0;
  for(int i=0;i<N;i++)err=max(err,abs(a[i]-b[i]));
  const double K=.20890894205034952;
  double poly[]={49./18,-1.5,.15,-1./90};
  double f[]={-231.,2016.,-9240.,73920.,13860.,-2464.,264.};
  for(int i=0;i<100;i++){
   int j=rng()%N;
   int X=j%5+5*(j/(N*5/L));
   C Y=0;
   for(int d=0;d<D;d++){
    auto apply=[&](int step){
     if(!d){
      int Z=(X+step+20*L)%L;
      return x[j+(Z/5-X/5)*(N*5/L)+(Z%5-X%5)];
     }
     int stride=5;for(int u=1;u<D-d;u++)stride*=L;
     int q=(j/stride)%L;
     int k=j+((q+step+20*L)%L-q)*stride;
     return d==1?polar(1.,tau*X*step/5)*x[k]:x[k];
    };
    Y+=2*K*x[j];
    for(int t=-3;t<=3;t++){
     Y+=(1+K)*poly[abs(t)]*apply(5*t);
     Y-=K*f[t+3]/78125*(apply(1-5*t)+apply(5*t-1));
    }
   }
   v=max(v,abs((3./D)*Y-y[j]));
  }
  cout<<D<<' '<<L<<' '<<v<<' '<<err<<' '<<abs(charge(a)/charge(x)-1)<<endl;
  assert(v<1e-9&&err<1e-10&&abs(charge(a)/charge(x)-1)<1e-9);
 }
}
