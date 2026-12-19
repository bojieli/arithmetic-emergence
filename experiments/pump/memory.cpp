// Independently solve for a spinor wave packet on a ring.
// Flat bands and nonflat bands have identical projectors.
#define main pump_entry
#include "pump.cpp"
#undef main
#include <complex>
#include <string>
using Z=complex<double>;
struct Spin {Z a,b;};
Spin step(Spin p,V h,double dt,bool flat){
  double r=norm(h);V n=unit(h);double u=dt*(flat?1.:r);
  Z c=cos(u),is(0,-sin(u));
  return {c*p.a+is*(n.z*p.a+Z(n.x,-n.y)*p.b),c*p.b+is*(Z(n.x,n.y)*p.a-n.z*p.b)};
}
int main(){
  cout<<setprecision(12)<<"mode,T,word,N,steps_each,mean,sd,peak,peak_prob,tail,prob_error\n";
  int n,l,b;double T;string w;
  while(cin>>n>>l>>b>>T>>w){
    vector<Spin> modes(n);
    for(int j=0;j<n;j++){
      double k=tau*j/n;
      V init=unit(Map{1,0,0,1,0,0}.H(k,0));
      Spin p{Z(-init.x,init.y)/sqrt(2.),1/sqrt(2.)};
      if(b>=2) p=b==3 ? Spin{0,1}:b==4 ? Spin{1/sqrt(2.),1/sqrt(2.)}:Spin{1,0};
      for(char op:w){
        int d=op=='p'?1:op=='m'?-1:0;
        if(b>=2){
          V X{1,0,0},Y{cos(k),sin(k),0};
          if(d) {p=step(p,d>0?X:Y,T,false);p=step(p,d>0?Y:X,T,false);}
          continue;
        }
        for(int i=0;i<l;i++){
          V h=Map{1,0,0,d,0,0}.H(k,tau*(i+.5)/l);
          p=step(p,h,T/l,b);
        }
      }
      modes[j]=p;
    }
    double mass=0,mean=0,m2=0,peak=-1,tail=0;int pos=0;
    for(int x=-n/2;x<n/2;x++){
      Z a=0,beta=0;
      for(int j=0;j<n;j++){
        Z plane=polar(1.,tau*x*j/n)/double(n);
        a+=modes[j].a*plane;beta+=modes[j].b*plane;
      }
      double px=std::norm(a)+std::norm(beta);
      if(px>peak){peak=px;pos=x;}
      mass+=px;mean+=px*x;m2+=px*x*x;
      if(abs(x)>=n*.4)tail+=px;
    }
    cout<<b<<','<<T<<','<<w<<','<<n<<','<<l<<','<<mean<<','<<sqrt(max(0.,m2-mean*mean))<<','<<pos<<','<<peak<<','<<tail<<','<<abs(mass-1)<<'\n';
  }
}
