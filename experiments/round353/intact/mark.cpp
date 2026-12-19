#define MARK
#include "trace.cpp"
int main(int argc,char**argv){
 int sub=atoi(argv[3]);Model prep(30,argv[1]),m(30,argv[2]);Moving calc(m);cout<<setprecision(11);
 for(int seed=11;seed<=14;seed++){
  mt19937_64 rng(3520000+seed*100+m.L);normal_distribution<double> rnd;
  V a(m.N);for(auto &x:a){double u=rnd(rng),v=rnd(rng);x=C(u,v);}
  prep.apply(a,2);normQ(a);
  for(int i=0;i<160;i++)prep.step(a,.5,1);
  int c=max_element(a.begin(),a.end(),[](C u,C v){return norm(u)<norm(v);})-a.begin();
  Mat tags(161);
  for(double eps:{0.,1.,.01,1e-5,1e-9,1e-13}){
   if(sub!=1&&eps>0&&eps<1)continue;
   V u=a,t(m.N);
   for(int i:calc.idx[c]){t[i]=a[i];u[i]*=sqrt(1-eps);}
   double Q=charge(t),Q0=charge(u);
   double low=1,low_best=1,late=0,best=0,drift=0,inc=0,bath=0;
   int time=161;vector<double> sample;
   for(int j=0;j<=160;j++){
    if(!eps)tags[j]=t;
    double err=0;for(int i=0;i<m.N;i++)err+=norm(t[i]-tags[j][i])/Q;
    err=sqrt(err);
    if(err>.1&&time==161)time=j;
    if(j==1||j==4||j==16||j==40||j==80||j==160)sample.push_back(err);
    drift=max({drift,abs(charge(t)/Q-1),abs(charge(u)/Q0-1)});
    int b=calc.best(t);double x=0,y=0,w=0;
    for(int i:calc.idx[c]){x+=norm(t[i])/Q;w+=norm(u[i])/Q;}
    for(int i:calc.idx[b])y+=norm(t[i])/Q;
    low=min(low,x);low_best=min(low_best,y);
    if(j>=80){late+=x/81;best+=y/81;bath+=w/81;}
    auto kick=[&](){
     for(int i=0;i<m.N;i++){
      double s=norm(u[i])+eps*norm(t[i]);C phase=polar(1.,.5*s/(2*sub*(1+.25*s)));
      u[i]*=phase;t[i]*=phase;
     }
    };
    if(j<160)for(int i=0;i<sub;i++){kick();m.apply(u,1);m.apply(t,1);kick();}
   }
   cout<<seed<<' '<<sub<<' '<<eps<<' '<<low<<' '<<low_best<<' '<<late<<' '<<best<<' '<<bath<<' '<<time;
   for(double z:sample)cout<<' '<<z;
   cout<<' '<<drift<<endl;
   assert(drift<1e-9);
  }
 }
}
