#define main prior
#include "../../round352/disorder/run.cpp"
#undef main
constexpr int L=20,N=L*L*L;
V basis(5*N);R theta(N);
double H(double p){return p<=0?0:-p*log(p);}
pair<double,double> gibbs(double E){
 double beta=0,lo=-64,hi=64;
 for(int i=0;i<60;i++){
  double z=0,y=0,x=0;
  for(double u:theta){double w=exp(-beta*u);z+=w;y+=u*w;x+=u*u*w;}
  double v=y/z;
  if(abs(v-E)<1e-11)return {log(z)+beta*E,beta};
  if(v>E)lo=beta;else hi=beta;beta=(lo+hi)/2;
 }
 abort();
}
void measure(Model&m,V a,double g,int t){
 double q=charge(a),peak=0,hs=0,U=0;
 for(C z:a){double s=norm(z);peak=max(peak,s);hs+=H(s/q);U-=4*g*(s-4*log1p(s/4))/q;}
 m.dft(a,L,5,-1);m.dft(a,L,L*5,-1);m.dft(a,L/5,L*L*5,-1);
 R p(N),bin(8);double K=0,he=0,hm=0,hb=0,total=0;
 for(int i=0;i<N;i++){
  C z=0;for(int j=0;j<5;j++)z+=conj(basis[5*i+j])*a[i/5*5+j];
  p[i]=norm(z)/q;K+=theta[i]*p[i];hm+=H(p[i]);total+=p[i];bin[int(theta[i]*16/tau)]+=p[i];
 }
 for(int i=0;i<N;i++)he+=H(theta[i]*p[i]/K);
 assert(abs(total-1.)<1e-10);
 for(double b:bin)hb+=H(b);
 pair<double,double> G=(t==0||t==160)?gibbs(K):make_pair(-1.,0.);
 cout<<" "<<q/N<<" "<<peak<<" "<<hs<<" "<<hm<<" "<<hb<<" "<<he<<" "<<K<<" "<<U<<" "<<K+U<<" "<<G.first<<" "<<G.second;
 for(double b:bin)cout<<" "<<b;
 cout<<"\n";
}
#ifndef SHADOW
int main(int argc,char**argv){
 int r=atoi(argv[1]);ifstream f(argv[2],ios::binary);
 for(int i=0;i<N;i++){
  f.read((char*)&theta[i],sizeof(double));
  f.read((char*)&basis[5*i],5*sizeof(C));assert(f);
 }
 Model m(L,argv[3]);cout<<setprecision(14);
 for(int sub:{1,2,4,8}){
  for(int b=0;b<N;b+=5)for(int i=0;i<5;i++)for(int j=0;j<5;j++){
   C u=0,v=0;
   for(int k=b;k<b+5;k++){
    C z=basis[5*k+i]*conj(basis[5*k+j]);
    u+=z*polar(1.,-theta[k]/sub);
    v+=z*exp(-2*(1-cos(theta[k])));
   }
   m.B[10*b+5*i+j]=u;m.B[10*b+5*i+j+25]=v;
  }
  for(int seed=35701;seed<=35708;seed++){
   mt19937_64 rng(seed);normal_distribution<double> dist;V x(N);
   for(auto&v:x){double u=dist(rng),w=dist(rng);v=C(u,w);}
   for(int filtered:{0,1}){
    V a=x;if(filtered)m.apply(a,2);normQ(a);
    for(double g:{.5,-.5,0.}){
     V v=a;
     for(int t=0;t<=160;t++){
      if(t%8==0){
       cout<<r<<' '<<seed<<' '<<filtered<<' '<<g<<' '<<sub<<' '<<t;
       measure(m,v,g,t);
      }
      if(t<160)for(int j=0;j<sub;j++)m.step(v,g/sub,1);
     }
    }
   }
   cout<<flush;
  }
 }
}
#endif
