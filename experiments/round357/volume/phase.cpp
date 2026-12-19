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
 int sub=atoi(argv[3]);Model op(l,argv[4]);for(int seed=71;seed<=82;seed++)for(int filter:{0,1}){
 mt19937_64 rng(seed*100+l);normal_distribution<double> rnd;V ref(n);
 for(auto &z:ref){double x=rnd(rng),y=rnd(rng);z={x,y};}
 if(filter)m.apply(ref,2);normQ(ref);
 V a=ref;
 auto read=[&](int t,V &v){cout<<l<<" "<<seed<<" "<<filter<<" 0.5 "<<t;measure(v);};
 read(0,a);for(int j=0;j<40*sub;j++)m.step(a,.5/sub,1);read(40,a);
 V A=a,B=a;
 for(int i=0;i<n;i++) if(i%5)A[i]=0.;else B[i]=0.;
 V T=B;op.apply(T,2);C z=0.;for(int i=0;i<n;i++)z+=conj(A[i])*T[i];
 C phase=polar(1.,-2*arg(z));V b=A,c=a;
 double change=0;
 for(int i=0;i<n;i++){b[i]+=phase*B[i];c[i]*=phase;change=max(change,abs(norm(a[i])-norm(b[i])));}
 auto energy=[&](V &u){V v=u;op.apply(v,2);double E=0;
 for(int i=0;i<n;i++)E+=real(conj(u[i])*v[i])-2*(norm(u[i])-4*log1p(norm(u[i])/4));
 return E/n;};
 double e=energy(a);read(41,b);
 cerr<<setprecision(14)<<seed<<" "<<filter<<" "<<arg(phase)<<" "<<change<<" "<<energy(b)-e<<" "<<e-energy(ref);
 for(int j=0;j<40*sub;j++)for(V *v:{&a,&b,&c})m.step(*v,.5/sub,-1);
 read(80,a);read(81,b);read(82,c);
 double err=0,ctrl=0;for(int i=0;i<n;i++){err+=norm(a[i]-ref[i]);ctrl+=norm(c[i]-phase*ref[i]);}
 cerr<<" "<<sqrt(err/n)<<" "<<sqrt(ctrl/n)<<" "<<energy(b)-e<<"\n";
 }
}
