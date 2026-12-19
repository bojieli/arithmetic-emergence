#define main prior
#include "../../round352/disorder/run.cpp"
#undef main
using Mat=vector<V>;
using row=vector<double>;
struct Peak {
 double energy,total,site;
 int center;
};
struct Moving {
 Model&m;int L;
 vector<U> idx;
 vector<U> p,q;
 Moving(Model&M):m(M),L(m.L),idx(m.N),p(3,U(m.N)),q(3,U(m.N)){
  for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int w=0;w<L;w++){
   int i=m.idx(x,y,w);
   for(int d=0;d<3;d++){int j=i,h=i;for(int n=0;n<5;n++){j=m.P[d][j];h=m.M[d][h];}p[d][i]=j;q[d][i]=h;}
   for(int a:{-5,0,5})for(int b:{-5,0,5})for(int c:{-5,0,5})idx[i].push_back(m.idx(x+a+L,y+b+L,w+c+L));
  }
 }
 U loc(int k){return {k%5+k/(5*L*L)*5,(k/(5*L))%L,k/5%L};}
 int distance(int a,int b){
  auto u=loc(a),v=loc(b);int maxd=0;
  for(int j=0;j<3;j++){int d=abs(u[j]-v[j]);maxd=max(maxd,min(d,L-d));}
  return maxd;
 }
 int best(const V&a){
  R x(m.N),y(m.N);
  for(int i=0;i<m.N;i++)x[i]=norm(a[i]);
  for(int d=0;d<3;d++){
   for(int i=0;i<m.N;i++)y[i]=x[i]+x[p[d][i]]+x[q[d][i]];
   swap(x,y);
  }
  return max_element(x.begin(),x.end())-x.begin();
 }
 row region(const V&a,const V&tag,int i,double Q,bool single=false){
  double x=0,y=0,z=0;
  auto accumulate=[&](int j){x+=norm(tag[j]);y+=norm(a[j]-tag[j]);z+=norm(a[j]);};
  if(single)accumulate(i);else for(int j:idx[i])accumulate(j);
  return {x/Q,y/Q,(z-x-y)/Q,z/Q};
 }
 void forward(V&a,V&t,double g,int sub){
  auto kick=[&](){if(g)for(int i=0;i<m.N;i++){
    double z=norm(a[i]);C u=polar(1.,g*z/(2*sub*(1+z/4)));a[i]*=u;t[i]*=u;
  }};
  for(int j=0;j<sub;j++){kick();m.apply(a,1);m.apply(t,1);kick();}
 }
 void test(int seed,int sub,int mode,V a,Mat &base){
  int c=max_element(a.begin(),a.end(),[](C u,C v){return norm(u)<norm(v);})-a.begin();
  if(mode==4){auto v=loc(c);c=m.idx(v[0]+11,v[1]+11,v[2]+11);}
  V t(m.N);
  for(int j:idx[c])t[j]=a[j];
  if(mode==1||mode==2){
   mt19937_64 rng(353100+seed);
   for(int j=0;j<m.N;j++)if(distance(j,c)>=11)a[j]*=polar(1.,uniform_real_distribution<double>(-.5*tau,.5*tau)(rng)*(mode==1?1.:.0001));
  }
  V ref=a;double Q=charge(t),N=charge(a);
  for(int s=0;s<=160;s++){
   if(mode==0)base[s]=a;
   C cross=0,ret=0;double qt=0,qb=0,qa=0,dist=0,dl=0;
   for(int j=0;j<m.N;j++){
    qt+=norm(t[j]);qb+=norm(a[j]-t[j]);qa+=norm(a[j]);
    cross+=conj(t[j])*(a[j]-t[j]);ret+=conj(ref[j])*a[j];
    dist+=norm(base[s][j]-a[j]);
   }
   for(int j:idx[c])dl+=norm(base[s][j]-a[j]);
   int k=best(t),w=best(a);
   cout<<seed<<' '<<sub<<' '<<mode<<' '<<c<<' '<<Q<<' '<<s<<' '<<distance(c,k)<<' '<<distance(c,w);
   for(auto A:{region(a,t,c,Q),region(a,t,k,Q),region(a,t,w,Q),region(a,t,c,Q,true)})for(double u:A)cout<<' '<<u;
   double err=max({abs(qt/Q-1),abs(qa/N-1),abs(qb/(N-Q)-1),abs(cross)/sqrt(Q*(N-Q))});
   cout<<' '<<norm(ret)/N/qa<<' '<<sqrt(dist/N)<<' '<<sqrt(dl/Q)<<' '<<err<<'\n';
   assert(err<1e-9);
   if(s!=160)forward(a,t,mode==3?0.:.5,sub);
  }
 }
};
#ifndef MARK
int main(int argc,char**argv){
 int sub=atoi(argv[3]);Model prep(30,argv[1]),m(30,argv[2]);Moving calc(m);cout<<setprecision(12);
 for(int seed=11;seed<=14;seed++){
  mt19937_64 rng(3520000+seed*100+m.L);normal_distribution<double> rnd;
  V a(m.N);for(auto &x:a){double u=rnd(rng),v=rnd(rng);x=C(u,v);}
  prep.apply(a,2);normQ(a);
  for(int i=0;i<160;i++)prep.step(a,.5,1);
  Mat base(161);
  for(int mode:{0,1,2,3,4})if(sub==1||mode==0||mode==3)calc.test(seed,sub,mode,a,base);
 }
}
#endif
