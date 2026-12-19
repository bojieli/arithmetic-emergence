#include <algorithm>
#include <cassert>
#include <cmath>
#include <complex>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
using C=complex<double>;using V=vector<C>;using R=vector<double>;
double tau=2*acos(-1.);
double charge(const V&x){double r=0;for(auto z:x)r+=norm(z);return r;}
double entropy(double x){return x>0?-x*log(x):0;}
double phase(double y){
 const double eta=1+(.2*log(84.79318771573914)-.8)*.04,m=2+eta+1/eta;
 const double Q0=2*m*(m-2),Q1=-2*m-(m-2)*(m+2);
 const double b=(Q1/Q0+Q0/12)/25,c=(2*m/Q0+Q1/6+Q0*Q0/90)/625;
 double u=y*(1+y*(-b+y*(2*b*b-c-y*.00004)))/25;
 return 2*asin(sqrt(u*(m-2-u)*(2-u)*(m-u)/4));
}
struct M{
 int D,L,N,plane;
 V B,T,U;
 R theta,spectralY;
 M(int d,int l,int n,int sub):D(d),L(l),N(n),plane(N/L/L),B(n*5),T(n),U(n*5),theta(n),spectralY(n){
  ifstream f("axes"+to_string(L)+".bin",ios::binary);R axis(L);
  f.read((char*)axis.data(),L*sizeof(double));
  for(int i=0;i<L*L/5;i++){
   C v[5][5];double base[5];
   for(int b=0;b<5;b++){
    f.read((char*)&base[b],sizeof(double));
    f.read((char*)v[b],5*sizeof(C));assert(f);
   }
   for(int q=0;q<plane;q++){
    int a=(i*plane+q)*5;assert(a+5<=N);
    double y=0;for(int j=q;j;j/=L)y+=axis[j%L]-axis[0];
    y+=(D-2)*axis[0];
    for(int b=0;b<5;b++){
     double t=phase((base[b]+y)*3/D);
     theta[a+b]=t;spectralY[a+b]=(base[b]+y)*3/D;C e=polar(1.,-t/sub);
     for(int j=0;j<5;j++){
      B[(a+b)*5+j]=v[b][j];
      for(int k=0;k<5;k++)U[(a+j)*5+k]+=v[b][j]*conj(v[b][k])*e;
     }
    }
   }
  }
 }
 void dft(V&a,int n,int stride,int sign){
  C w[30][30],x[30],h[30];
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)w[i][j]=polar(1.,sign*tau*i*j/n);
  int m=n/5;double sc=1./sqrt(n);
  for(int b=0;b<N;b+=n*stride)for(int s=b;s<b+stride;s++){
   for(int i=0;i<n;i++)x[i]=a[s+i*stride];
   if(n<10){
    for(int k=0;k<n;k++){C z=0.;for(int i=0;i<n;i++)z+=w[k][i]*x[i];a[s+k*stride]=z*sc;}
   }else{
    for(int k=0;k<5;k++)for(int j=0;j<m;j++){
     C z=0.;for(int i=0;i<5;i++)z+=w[k][i*m]*x[j+i*m];
     h[k*m+j]=z*w[k][j];
    }
    if(m==2)for(int k=0;k<5;k++){
     a[s+k*stride]=(h[k*2]+h[k*2+1])*sc;
     a[s+(k+5)*stride]=(h[k*2]-h[k*2+1])*sc;
    }
    if(m==6)for(int k=0;k<5;k++)for(int i=0;i<m;i++){C z=0.;for(int j=0;j<m;j++)z+=w[5*i][j]*h[k*m+j];a[s+(k+5*i)*stride]=z*sc;}
    if(m==4)for(int k=0;k<5;k++){
     C x=h[4*k]+h[4*k+2],y=h[4*k]-h[4*k+2],z=h[4*k+1]+h[4*k+3],t=C(0,sign)*(h[4*k+1]-h[4*k+3]);
     a[s+k*stride]=(x+z)*sc;a[s+(k+5)*stride]=(y+t)*sc;
     a[s+(k+10)*stride]=(x-z)*sc;a[s+(k+15)*stride]=(y-t)*sc;
    }
   }
  }
 }
 void fft(V&x,int sign){
  int stride=5;
  for(int i=D-1;i>0;i--){dft(x,L,stride,sign);stride*=L;}
  dft(x,L/5,stride,sign);
 }
 void project(V&x,bool inv=false){
  if(!inv)fft(x,-1);
  for(int i=0;i<N;i+=5)for(int j=0;j<5;j++){
   C y=0.;for(int k=0;k<5;k++)y+=(inv?B[(i+k)*5+j]:conj(B[(i+j)*5+k]))*x[i+k];
   T[i+j]=y;
  }
  x.swap(T);if(inv)fft(x,1);
 }
 void apply(V&x){
  fft(x,-1);
  for(int i=0;i<N;i+=5)for(int j=0;j<5;j++){
   C y=0.;for(int k=0;k<5;k++)y+=U[(i+j)*5+k]*x[i+k];T[i+j]=y;
  }
  x.swap(T);fft(x,1);
 }
 void kick(V&x,double g){if(g!=0)for(C&z:x){double r=norm(z);z*=polar(1.,g*r/(1+.25*r));}}
 double bias(V&x,int type){
  if(type==0)return 0;
  project(x);double beta=2;
  if(type==2){
   R a(N);for(int i=0;i<N;i++)a[i]=2*(1-cos(theta[i]));
   double l=0,h=64;for(int it=0;it<45;it++){
    beta=.5*(l+h);double w=0;
    for(int i=0;i<N;i++)w+=norm(x[i])*(theta[i]-1.2)*exp(-a[i]*beta);
    if(w>0)l=beta;else h=beta;
   }
  }
  if(type==3){
   R a(N),w(N),logs(N);
   for(int i=0;i<N;i++){a[i]=2*(1-cos(theta[i]));w[i]=norm(x[i]);logs[i]=log(w[i]);}
   auto excess=[&](double b){
    double mass=0,term=0;
    for(int i=0;i<N;i++){double v=w[i]*exp(-a[i]*b);mass+=v;term+=v*(logs[i]-a[i]*b);}
    return log(mass)-term/mass-log(.1*N);
   };
   double l=0,h=64;
   assert(excess(l)>0&&excess(h)<0);
   for(int j=0;j<44;j++){beta=(l+h)/2;if(excess(beta)>0)l=beta;else h=beta;}
   assert(abs(excess(beta))<1e-9);
  }
  for(int i=0;i<N;i++)x[i]*=exp(-beta*(1-cos(theta[i])));
  project(x,true);return beta;
 }
 void measure(V x,double g){
  double Q=charge(x),hs=0,hm=0,hb=0,I=0,K=0,W=0,pk=0,big=0;
  for(C z:x){double r=norm(z);hs+=entropy(r/Q);I+=r*r/Q;pk=max(pk,r);big+=r>=10?r/Q:0;W-=4*g*(r-4*log1p(.25*r))/Q;}
  project(x);R bins(8);assert(abs(charge(x)/Q-1)<1e-9);
  for(int i=0;i<N;i++){double t=theta[i],p=norm(x[i])/Q;hm+=entropy(p);bins[int(t*16/tau)]+=p;K+=t*p;}
  for(double b:bins)hb+=entropy(b);
  cout<<Q/N<<' '<<hs<<' '<<hm<<' '<<hb<<' '<<I<<' '<<pk<<' '<<big<<' '<<K<<' '<<W<<' '<<K+W<<'\n';
 }
};
#ifndef CHECK
int main(int argc,char**argv){
 int D=atoi(argv[1]),L=atoi(argv[2]),sub=atoi(argv[3]),seed=atoi(argv[4]),N=1;
 for(int i=0;i<D;i++)N*=L;
 M m(D,L,N,sub);
 mt19937_64 rng(seed+L*1000+D*100000);normal_distribution<double> gen;V a(N);
 for(C&z:a){double x=gen(rng),y=gen(rng);z=C(x,y);}
 cout<<setprecision(13);
 for(int type:{1,2,0,3})for(double g:{.5,-.5,0.}){
  if(g!=.5&&(type!=1||sub!=4||(g==0.&&seed!=35901)))continue;
  if(type==0&&sub==8)continue;
  if(argc>5&&type!=atoi(argv[5]))continue;
  if(argc<=5&&type==3)continue;
  V x=a;double beta=m.bias(x,type);double normal=sqrt(N/charge(x));for(C&z:x)z*=normal;
  for(int t=0;t<=160;t++){
   if(t%8==0){
    cout<<D<<' '<<L<<' '<<seed<<' '<<type<<' '<<g<<' '<<sub<<' '<<t<<' '<<beta<<' ';
    m.measure(x,g);
   }
   if(t==160)break;
   m.kick(x,.5*g/sub);
   for(int i=0;i<sub;i++){m.apply(x);m.kick(x,(i==sub-1?.5:1)*g/sub);}
  }
  cout<<flush;
 }
}

#endif
