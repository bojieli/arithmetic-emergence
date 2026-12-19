#define main old_main
#include "run.cpp"
#undef main
double entropy(const V& a){
 double q=charge(a),s=0;
 for(auto x:a){double p=norm(x)/q;if(p>0)s-=p*log(p);}
 return s;
}
int main(int argc,char**argv){
 int L=atoi(argv[1]);Model m(L,argv[2]);int n=m.N;
 V basis(n*5);ifstream f(string(argv[2])+".V",ios::binary);f.read((char*)basis.data(),basis.size()*sizeof(C));assert(f);
 cout<<setprecision(14);
 auto measure=[&](V a){
  double peak=0;for(auto z:a)peak=max(peak,norm(z));
  cout<<" "<<entropy(a)<<" "<<peak<<" "<<charge(a)/n;
  m.dft(a,L,5,-1);m.dft(a,L,L*5,-1);m.dft(a,L/5,L*L*5,-1);
  V b(n);
  for(int i=0;i<n;i+=5)for(int j=0;j<5;j++)for(int k=0;k<5;k++)b[i+j]+=basis[i*5+5*j+k]*a[i+k];
  assert(abs(charge(a)-charge(b))<1e-10*n);
  cout<<" "<<entropy(b);
 };
 for(int seed=41;seed<=48;seed++)for(int filter:{0,1}){
  mt19937_64 rng(seed*100+L);normal_distribution<double> rnd;V ref(n);
  for(auto &z:ref){double x=rnd(rng),y=rnd(rng);z={x,y};}
  if(filter)m.apply(ref,2);normQ(ref);
  for(double g:{0.,.5,-.5}){
   V a=ref;cout<<L<<" "<<seed<<" "<<filter<<" "<<g;measure(a);
   for(int t=0;t<160;t++)m.step(a,g,1);
   measure(a);
   for(int t=0;t<160;t++)m.step(a,g,-1);
   double err=0;for(int j=0;j<n;j++)err+=norm(a[j]-ref[j]);
   cout<<" "<<sqrt(err/n)<<endl;
  }
 }
}
