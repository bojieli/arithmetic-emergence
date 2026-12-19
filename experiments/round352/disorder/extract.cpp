#define main original
#include "run.cpp"
#undef main
int main(int argc,char**argv){
 Model m(30,argv[1]);int sub=atoi(argv[2]);cout<<setprecision(17);
 for(int ctl=(argc==4?1:0);ctl<=(argc==4?3:0);ctl++)for(int seed=11;seed<=(sub==1?14:12);seed++){
  mt19937_64 rng(3520000+seed*100+m.L);normal_distribution<double> rnd;
  V a(m.N);for(auto &x:a){double u=rnd(rng),v=rnd(rng);x=C(u,v);}
  if(ctl!=3)m.apply(a,2);normQ(a);
  for(int t=0;t<160*sub;t++)m.step(a,(ctl==1?0:ctl==2?-.5:.5)/sub,1);
  int i=max_element(a.begin(),a.end(),[](C x,C y){return norm(x)<norm(y);})-a.begin();
  int x=(i%5)+(i/(5*m.L*m.L))*5,y=(i/(5*m.L))%m.L,z=i/5%m.L;
  for(int j:{-5,0,5})for(int k:{-5,0,5})for(int l:{-5,0,5}){
   auto b=a[m.idx(x+j+m.L,y+k+m.L,z+l+m.L)];
   cout<<(ctl?-ctl:sub)<<' '<<seed<<' '<<j/5<<' '<<k/5<<' '<<l/5<<' '<<real(b)<<' '<<imag(b)<<'\n';
  }
 }
}
