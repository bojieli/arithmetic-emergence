#include <vector>
#include <cmath>
#include <complex>
#include <fstream>
#include <iostream>
#include <random>
#include <algorithm>
#include <cassert>
#include <iomanip>
using namespace std;
using C=complex<double>;using V=vector<C>;using R=vector<double>;
using U=vector<int>;
double charge(const V& a){double s=0;for(C x:a)s+=norm(x);return s;}
void normQ(V& a){double k=sqrt(a.size()/charge(a));for(auto &z:a)z*=k;}
const double tau=2*acos(-1.);
struct Model{
 int L,H,N;V B,T;
 vector<U> P,M;
 Model(int l,const char *file):L(l),H(l/5),N(l*l*l),B(10*N),T(N),P(3,U(N)),M(3,U(N)){
  ifstream f(file,ios::binary);f.read((char*)B.data(),B.size()*sizeof(C));assert(f.gcount()==B.size()*sizeof(C));
  for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<L;z++)for(int d=0;d<3;d++){
   int a=idx(x,y,z);
   P[d][a]=idx(x+(d==0),y+(d==1),z+(d==2));M[d][a]=idx(x+L-(d==0),y+L-(d==1),z+L-(d==2));
  }
 }
 int idx(int x,int y,int z){return (((x%L/5)*L+y%L)*L+z%L)*5+x%5;}
 void dft(V&a,int n,int stride,int sign){
  // Factor N=5*m or use the short transform directly.
  C w[40][40],x[40],h[40];
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)w[i][j]=polar(1.,sign*tau*i*j/n);
  int m=n/5;double scale=1./sqrt(n);
  for(int b=0;b<N;b+=n*stride)for(int s=b;s<b+stride;s++){
   for(int i=0;i<n;i++)x[i]=a[s+i*stride];
   if(n<10){
    for(int k=0;k<n;k++){C z=0.;for(int i=0;i<n;i++)z+=w[k][i]*x[i];a[s+k*stride]=z*scale;}
   }else{
    for(int k=0;k<5;k++)for(int j=0;j<m;j++){
     C z=0.;for(int i=0;i<5;i++)z+=w[k][i*m]*x[j+i*m];
     h[k*m+j]=z*w[k][j];
    }
    for(int k=0;k<5;k++)for(int i=0;i<m;i++){
     C z=0.;for(int j=0;j<m;j++)z+=w[i*5][j]*h[k*m+j];
     a[s+(k+i*5)*stride]=z*scale;
    }
   }
  }
 }
 void apply(V&a,int type){
  dft(a,L,5,-1);dft(a,L,L*5,-1);dft(a,H,L*L*5,-1);
  for(int i=0;i<N;i+=5){
   C *b=B.data()+i*10+25*(type==2);
   for(int j=0;j<5;j++){
    C z=0.;for(int k=0;k<5;k++)z+=(type==-1?conj(b[k*5+j]):b[5*j+k])*a[i+k];
    T[i+j]=z;
   }
  }
  a.swap(T);
  dft(a,H,L*L*5,1);dft(a,L,L*5,1);dft(a,L,5,1);
 }
 void kick(V&a,double g){if(g!=0)for(auto &z:a){double w=norm(z);z*=polar(1.,.5*g*w/(1+.25*w));}}
 void step(V&a,double g,int sign,bool frozen=false){
  kick(a,g*sign);if(!frozen)apply(a,sign);kick(a,g*sign);
 }
 void run(int seed,int kind,double g,int steps){
  mt19937_64 rng(3520000+seed*100+L);normal_distribution<double> rnd;
  V a(N);for(auto &x:a){double u=rnd(rng),v=rnd(rng);x=C(u,v);if(kind==1)x/=abs(x);}
  if(kind==2)apply(a,2);
  if(kind>=3){fill(a.begin(),a.end(),0.);a[0]=1.;}
  normQ(a);V ref=a;
  double drift=0,cube0=0,cubemax=0,cubesum=0,cube2=0,peak=0,ipr0=0,iprmax=0,iprsum=0,fid=0,reverse=0;
  int streak=0,maxrun=0,maxfixed=0,ft=0,time=0;
  R u(N),v(N);U run(N);
  for(int t=0;t<=steps;t++){
   double q=charge(a);drift=max(drift,abs(q/N-1));C ret=0;double ipr=0;
   for(int i=0;i<N;i++){u[i]=norm(a[i])/q;peak=max(peak,u[i]);ipr+=u[i]*u[i];ret+=conj(ref[i])*a[i];}
   if(t>=32&&norm(ret)/q/N>fid){fid=norm(ret)/q/N;ft=t;}
   for(int j=0;j<3;j++){
    for(int i=0;i<N;i++)v[i]=u[i]+u[P[j][i]]+u[M[j][i]];
    u.swap(v);
   }
   double best=0;
   for(int i=0;i<N;i++){best=max(best,u[i]);run[i]=u[i]>=.1?run[i]+1:0;maxfixed=max(maxfixed,run[i]);}
   streak=best>=.1?streak+1:0;maxrun=max(maxrun,streak);
   if(best>cubemax){cubemax=best;time=t;}
   iprmax=max(ipr,ipr*N);
   if(t==0){cube0=best;ipr0=ipr*N;}
   if(t>=steps/2){cubesum+=best;cube2+=best*best;iprsum+=ipr*N;}
   if(t==8&&seed==0){V b=a;for(int i=0;i<8;i++)step(b,g,-1,kind==4);for(int i=0;i<N;i++)reverse+=norm(b[i]-ref[i])/N;}
   if(t<steps)step(a,g,1,kind==4);
  }
  int m=steps-steps/2+1;cubesum/=m;
  cout<<L<<' '<<seed<<' '<<kind<<' '<<g<<' '<<steps<<' '<<drift<<' '<<sqrt(reverse)<<' '<<cube0<<' '<<cubemax<<' '<<time<<' '<<cubesum<<' '<<sqrt(max(0.,cube2/m-cubesum*cubesum))<<' '<<peak<<' '<<ipr0<<' '<<iprmax<<' '<<iprsum/m<<' '<<maxrun<<' '<<maxfixed<<' '<<fid<<' '<<ft<<endl;
  assert(drift<1e-9&&reverse<1e-18);
 }
 void impulse(){
  V a(N);a[0]=1.;apply(a,1);
  for(int i=0;i<N;i++)cout<<i<<' '<<a[i].real()<<' '<<a[i].imag()<<'\n';
 }
};
int main(int argc,char**argv){
 int n=atoi(argv[1]);Model m(n,argv[2]);cout<<setprecision(13);
 if(argc>3){m.impulse();return 0;}
 for(int seed=0;seed<6;seed++)for(int kind=0;kind<3;kind++)for(double g:{0.,.5,-.5})m.run(seed,kind,g,160);
 for(double g:{0.,.5,-.5}){
  m.run(0,3,g,160);
  if(n<=20)m.run(0,0,g,1280);
 }
 m.run(0,4,.5,160);return 0;
}
