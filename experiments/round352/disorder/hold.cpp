#define main original
#include "run.cpp"
#undef main
double star(Model&m,const V&a,int i,int r){double s=norm(a[i]);for(int k:{0,1,2}){
 int p=i,q=i;for(int l=0;l<r;l++){p=m.P[k][p];q=m.M[k][q];}
 s+=norm(a[p])+norm(a[q]);
}return s;}
void run2(Model&m,int seed,int kind,double g,int r,int sub,int end){
 mt19937_64 rng(3520000+seed*100+m.L);normal_distribution<double> rnd;
 V a(m.N);for(auto &x:a){double u=rnd(rng),v=rnd(rng);x=C(u,v);}
 if(kind==2)m.apply(a,2);normQ(a);
 int count=0,w=0,h=0,wmax=0,hmax=0,n30=0,n60=0,n0=0;
 double maxpre=0,best=0,min1=1e30,min5=1e30,m1=0,m5=0,mnear=0,drift=0,z0=0;
 C corr=0,prev=0;
 auto hot=[&](){return max_element(a.begin(),a.end(),[](C x,C y){return norm(x)<norm(y);})-a.begin();};
 int i=0;maxpre=norm(a[hot()]);
 for(int t=0;t<=end;t++){
  if(t==160){i=hot();best=norm(a[i]);n0=count_if(a.begin(),a.end(),[](C x){return norm(x)>=30;});}
  if(t>=160){
   double s=norm(a[i]),b=star(m,a,i,5);
   if(t>160){C z=a[i]*conj(prev);corr+=z/abs(z);}
   prev=a[i];count++;m1+=s;m5+=b;mnear+=star(m,a,i,1);
   min1=min(min1,s);min5=min(min5,b);
   if(s>=30)n30++;if(b>=60)n60++;
   w=s>=30?w+1:0;h=b>=60?h+1:0;wmax=max(wmax,w);hmax=max(hmax,h);
  }
  if(t%32==0)drift=max(drift,abs(charge(a)/m.N-1));
  if(t<end)for(int j=0;j<sub;j++)m.step(a,g/sub,1);
 }
 int n1=count_if(a.begin(),a.end(),[](C x){return norm(x)>=30;});
 cout<<m.L<<' '<<r<<' '<<seed<<' '<<kind<<' '<<g<<' '<<sub<<' '<<end<<' '<<maxpre<<' '<<best<<' '<<i<<' '<<min1<<' '<<m1/count<<' '<<min5<<' '<<m5/count<<' '<<mnear/count<<' '<<n30<<' '<<n60<<' '<<wmax<<' '<<hmax<<' '<<n0<<' '<<n1<<' '<<abs(corr)/(count-1)<<' '<<arg(corr)<<' '<<drift<<endl;
}
int main(int argc,char**argv){
 int n=atoi(argv[1]),r=atoi(argv[3]),sub=atoi(argv[4]);Model m(n,argv[2]);cout<<setprecision(12);
 if(argc>5){for(int seed=11;seed<=atoi(argv[5]);seed++)run2(m,seed,2,.5,r,sub,atoi(argv[6]));return 0;}
 for(int seed=11;seed<=(r?14:11);seed++){
  for(double g:{.5,-.5,0.})run2(m,seed,2,g,r,sub,320);
  run2(m,seed,0,.5,r,sub,320);
 }
}
