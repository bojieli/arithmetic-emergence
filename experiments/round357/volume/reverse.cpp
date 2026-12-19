#define main old_main
#include "run.cpp"
#undef main
int main(int argc,char**argv){
 int l=atoi(argv[1]);Model m(l,argv[2]);int n=m.N,h=l/5,d=0;
 auto low=[&](int i){return 4*min(i%h,h-i%h)<=h;};
 U mask(n);
 for(int x=0;x<h;x++)for(int y=0;y<l;y++)for(int z=0;z<l;z++)for(int j=1;j<5;j++){
 int i=m.idx(5*x+j,y,z);
 if(low(x)&&low(y)&&low(z))mask[i]=1,d++;
 }
 cout<<setprecision(16);
 auto measure=[&](V a){
 double A=0,B=0,pk=0,p=0;
 for(int i=0;i<n;i++)if(i%5==0){A+=norm(a[i]);pk=max(pk,norm(a[i]));}else B+=norm(a[i]);
 m.dft(a,l,5,-1);m.dft(a,l,l*5,-1);m.dft(a,h,l*l*5,-1);
 for(int i=0;i<n;i++)if(mask[i])p+=norm(a[i]);
 cout<<" "<<d<<" "<<A/(A+B)<<" "<<pk*n/(5*A)<<" "<<p/B<<" "<<(A+B)/n<<"\n";
 };
 for(int seed=71;seed<=82;seed++)for(int filter:{0,1}){
 mt19937_64 rng(seed*100+l);normal_distribution<double> rnd;V ref(n);
 for(auto &z:ref){double x=rnd(rng),y=rnd(rng);z={x,y};}
 if(filter)m.apply(ref,2);normQ(ref);
 V a=ref;
 auto read=[&](int t,V &v){cout<<l<<" "<<seed<<" "<<filter<<" 0.5 "<<t;measure(v);};
 read(0,a);for(int j=0;j<40;j++)m.step(a,.5,1);read(40,a);
 V b=a;
 m.dft(b,l,5,-1);m.dft(b,l,l*5,-1);m.dft(b,h,l*l*5,-1);
 uniform_real_distribution<double> phase(0.,tau);
 for(int i=0;i<n;i++)if(i%5)b[i]*=polar(1.,phase(rng));
 m.dft(b,h,l*l*5,1);m.dft(b,l,l*5,1);m.dft(b,l,5,1);
 read(41,b);
 for(int j=0;j<40;j++){m.step(a,.5,-1);m.step(b,.5,-1);}
 read(80,a);read(81,b);
 double err=0;for(int i=0;i<n;i++)err+=norm(a[i]-ref[i]);
 cerr<<seed<<" "<<filter<<" "<<sqrt(err/n)<<"\n";
 }
 mt19937_64 rng(358);normal_distribution<double> rnd;V a(n);
 for(int seed=0;seed<8000;seed++){
 for(auto &z:a){double x=rnd(rng),y=rnd(rng);z={x,y};}
 normQ(a);cout<<l<<" "<<seed<<" 2 0 0";measure(a);}
}
