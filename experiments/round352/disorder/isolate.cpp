#define main original
#include "run.cpp"
#undef main
double hamiltonian(Model&m,V a,double g){
 V y=a;m.apply(y,2);
 double e=0;for(int i=0;i<m.N;i++){
  double s=norm(a[i]);
  e+=real(conj(a[i])*y[i])-4*g*(s-4*log1p(s/4));
 }
 return e/charge(a);
}
void isolate(Model&prep,Model&m,int sub,int seed,int kind){
 mt19937_64 rng(3520000+seed*100+m.L);normal_distribution<double> rnd;
 V a(m.N);for(auto &x:a){double u=rnd(rng),v=rnd(rng);x=C(u,v);}
 prep.apply(a,2);normQ(a);
 for(int t=0;t<160;t++)prep.step(a,.5,1);
 int i=max_element(a.begin(),a.end(),[](C x,C y){return norm(x)<norm(y);})-a.begin();
 int x=(i%5)+(i/(5*m.L*m.L))*5,y=(i/(5*m.L))%m.L,z=i/5%m.L;
 U b;V v(m.N);
 for(int j:{-5,0,5})for(int k:{-5,0,5})for(int l:{-5,0,5}){
  int u=m.idx(x+j+m.L,y+k+m.L,z+l+m.L);v[u]=a[u];
  if(kind==2)v[u]*=polar(1.,uniform_real_distribution<double>(0.,tau)(rng));
  b.push_back(u);
 }
 double g=kind==1?0.:.5;
 double q=charge(v),E=hamiltonian(m,v,g),drift=0,mn=1.,late=0,peak=0,qp=0;
 for(int t=0;t<=160;t++){
  double s=0;for(int j:b)s+=norm(v[j])/q;
  mn=min(mn,s);
  if(t>=80){late+=s/81;double w=0;for(auto y:v)w=max(w,norm(y));peak+=w/q/81;}
  if(t%8==0)drift=max(drift,abs(hamiltonian(m,v,g)-E));
  qp=max(qp,abs(charge(v)/q-1));
  if(t<160)for(int j=0;j<sub;j++)m.step(v,g/sub,1);
 }
 cout<<seed<<' '<<kind<<' '<<sub<<' '<<i<<' '<<norm(a[i])<<' '<<q<<' '<<E<<' '<<drift<<' '<<mn<<' '<<late<<' '<<peak<<' '<<qp<<endl;
}
int main(int argc,char**argv){
 Model prep(30,argv[1]),m(30,argv[2]);int sub=atoi(argv[3]);cout<<setprecision(12);
 for(int seed=11;seed<=14;seed++)for(int kind=0;kind<(sub==1?3:1);kind++)isolate(prep,m,sub,seed,kind);
}
