#include <cmath>
#include <complex>
#include <iostream>
#include <fstream>
#include <vector>
#include <array>
#include <iomanip>
#include <cassert>
#include <chrono>
#include <algorithm>
using namespace std;
using Z=complex<double>;
using Vec=vector<Z>;
const int M=500,H=150,N=M*H;
const double pi=acos(-1.),dt=.2;
double lx[M],ly[H],cx,cy;
int wrap(int x,int n=M){return x<0?x+n:x>=n?x-n:x;}
double cell(int i){return i%5==0?1.:.30901699437494745;}
double force(double x){return x==0?0:x*(.1*log(x*x)-1.3);}
double osc(double t){
 int n=ceil(abs(t)*256)+1;
 double h=t/n,a=1,b=0;
 for(int i=0;i<n;i++){
  double k=force(a),l=force(a+h*b/2),m=force(a+h*(b+h*k/2)/2),p=force(a+h*(b+h*l/2));
  a+=h*(b+h*(k+l+m)/6); b+=h*(k+2*l+2*m+p)/6;
 }return a;
}
double cubic(int i,double u){
 double a=1;for(int k=-1;k<=2;k++)if(i!=k)a*=(u-k)/(i-k);return a;
}
void transverse(const Vec& u,Vec& v){
 Z phase[5];for(int i=0;i<5;i++)phase[i]=polar(1.,4*pi*i/5);
 for(int y=0;y<H;y++)for(int x=0;x<M;x++){
  int j=x+M*y;
  Z t=phase[x%5];
  v[j]=(.2*(lx[x]+ly[y])-5.)*u[j]+u[wrap(x-5)+M*y]+u[wrap(x+5)+M*y]+u[x+M*wrap(y-5,H)]+u[x+M*wrap(y+5,H)]
  +.25*(u[wrap(x-1)+M*y]+u[wrap(x+1)+M*y]+t*u[x+M*wrap(y+1,H)]+conj(t)*u[x+M*wrap(y-1,H)]);
 }
}
double dot(const Vec&a,const Vec&b){
 double v=0;
 for(int i=0;i<N;i++)v+=a[i].real()*b[i].real()+a[i].imag()*b[i].imag();
 return v;
}
struct Basis{
 vector<Vec> Q;
 vector<double> diag,off;
 double size;
 Basis(int k,bool readout){
  Vec u(N),v(N);
  if(readout){
   double n=0;
   for(int i=-2;i<=2;i++)n+=cell(i)*cell(i);
   for(int i=-2;i<=2;i++)u[wrap(i)]=cell(i)/n;
  }else{
   for(int i=0;i<N;i++)u[i]=exp(lx[i%M]+ly[i/M])*cell(i%M);
  }
  size=sqrt(dot(u,u)); for(auto& a:u)a/=size;
  double worst=0,ortho=0;
  for(int j=0;j<k;j++){
   Q.emplace_back(u);
   transverse(u,v);
   if(j)for(int i=0;i<N;i++)v[i]-=off.back()*Q[j-1][i];
   double a=dot(v,u);diag.push_back(a);
   for(int i=0;i<N;i++)v[i]-=a*u[i];
   // Real orthogonalization is valid on the conjugate y-reflection subspace.
   // Enforce its symmetry before removing roundoff components.
   for(int i=0;i<=H/2;i++)for(int x=0;x<M;x++){
    int r=i*M+x,s=wrap(-i,H)*M+x;
    Z q=(v[r]+conj(v[s]))*.5;v[r]=q;v[s]=conj(q);
   }
   for(auto &q:Q){
    double c=dot(q,v);worst=max(worst,abs(c));
    for(int i=0;i<N;i++)v[i]-=q[i]*c;
   }
   double b=sqrt(dot(v,v));off.push_back(b);assert(b>1e-8);
   for(int i=0;i<N;i++)u[i]=v[i]/b;
   ortho=max(ortho,abs(dot(Q[0],u)));
  }
  cerr<<"basis "<<k<<" max reorthogonalization "<<worst<<" max overlap with first "<<ortho<<endl;
 }
};
struct State{
 int k;Vec z,p;
 State(int k):k(k),z(k*M),p(k*M){}
 void step(const Basis& B,const double* a){
  for(int w=0;w<M;w++){
   double r=a[w]*a[w],f=-1+(.1*log(max(1e-100,r)))+(r>1e-100?.2:0.);
   auto prev=&p[w*k];
   auto cur=&z[w*k];
   auto l=&z[wrap(w-1)*k],h=&z[wrap(w+1)*k],s=&z[wrap(w-5)*k],t=&z[wrap(w+5)*k];
   for(int j=0;j<k;j++){
    Z d=(f-2.5+B.diag[j])*cur[j]+s[j]+t[j]+.25*(l[j]+h[j]);
    if(j)d+=B.off[j-1]*cur[j-1];
    if(j+1<k)d+=B.off[j]*cur[j+1];
    prev[j]=2.*cur[j]-prev[j]+dt*dt*d;
   }
  }
  z.swap(p);
 }
};
void mask(const Basis&A,const Basis&B,const Vec&u,Vec&v,int k,int l,double center){
 // Pair y and -y analytically. Both transverse bases obey conjugate reflection.
 for(int w=0;w<M;w++){
  double d=remainder(w-center,double(M));
  if(abs(d)>40)continue;
  for(int y=0;y<=40;y++)for(int x=-40;x<=40;x++){
   if(d*d+x*x+y*y>1600+1.e-10)continue;
   int i=wrap(x)+M*y;
   Z r=0,s=0;
   for(int j=0;j<k;j++){
    r+=A.Q[j][i].real()*u[w*k+j];
    s+=A.Q[j][i].imag()*u[w*k+j];
   }
   for(int j=0;j<l;j++){
    Z z=B.Q[j][i];
    v[w*l+j]+=(y?1.:.5)*(z.real()*r+z.imag()*s);
   }
  }
 }
}
void simulate(const Basis&A,const Basis&B,int k,int l,double v,int age,int id,int label,double amp,double pilot){
 double a[M],p[M],g=1/sqrt(1-v*v/1.01);
 State pre(k),post(l);
 for(int w=0;w<M;w++)for(int j=0;j<2;j++){
  double x=.2*(w>M/2?w-M:w),t=-dt*j;
  double s=g*(t-v*x/1.01),r=g*(x-v*t);
  double env=exp(-.05*r*r/1.01);
  (j?p:a)[w]=osc(s)*env*amp;
  (j?pre.p:pre.z)[w*k]=polar(.004*A.size*env*pilot,sqrt(1.3+.25*1.381966011250105)*s);
 }
 for(int i=-age;i<=600;i++){
  double b[M],vel[M],cs=0,sn=0;
  for(int w=0;w<M;w++){
   double y=a[w],f=0,e=0;
   for(int j:{-1,1,-5,5}){
    double d=a[wrap(w+j)]-y;
    double scale=abs(j)==1?.25:1.;
    f+=scale*d;e+=scale*d*d;
   }
   double c=cx+cy+.1*log(max(y*y,1.e-100));
   f+=(c-1)*y;
   b[w]=2*y-p[w]+dt*dt*f;
   vel[w]=(y-p[w])/dt+.5*dt*f;
   e=.5*e+(1.1-c)*y*y+vel[w]*vel[w];
   cs+=e*cos(2*pi*w/M);sn+=e*sin(2*pi*w/M);
  }
  double center=M*atan2(sn,cs)/(2*pi);
  if(i==0){
   mask(A,B,pre.z,post.z,k,l,center);
   mask(A,B,pre.p,post.p,k,l,center);
  }
  if(i>=0){
   int w0=floor(center);Z carrier=0,tag=0;
   for(int j=-1;j<=2;j++){
    int w=wrap(w0+j);
    double q=cubic(j,center-w0);
    carrier+=q*Z(a[w],-vel[w]/sqrt(1.3));
    tag+=q*B.size*post.z[w*l];
   }
   cout<<id<<" "<<label<<" "<<i<<" "<<center*.2<<" "<<carrier.real()<<" "<<carrier.imag()<<" "<<tag.real()<<" "<<tag.imag()<<"\n";
  }
  if(i<600){
   if(i<0)pre.step(A,a);else post.step(B,a);
   copy(a,a+M,p);copy(b,b+M,a);
  }
 }
}
int main(){
 ifstream in("profiles.txt");in>>cx;for(auto&x:lx)in>>x;in>>cy;for(auto&y:ly)in>>y;
 assert(in);cout<<setprecision(17);
 auto t=chrono::steady_clock::now();
 auto elapsed=[&](){auto now=chrono::steady_clock::now();auto delta=chrono::duration<double>(now-t).count();t=now;return delta;};
 Basis A(96,false),B(192,true);
 cerr<<"basis seconds "<<elapsed()<<endl;

 ifstream cases("cases.txt");int id;
 double width,a,v,E,velocity,x,y,scale,pilot,ra,rv;
 while(cases>>id>>width>>a>>v>>E>>velocity>>x>>y>>scale>>pilot>>ra>>rv){
   simulate(A,B,96,192,v,230,id,0,scale,pilot);
   simulate(A,B,96,192,rv,230,id,1,ra,1.);
   cerr<<id<<" elapsed "<<elapsed()<<endl;
 }
}
