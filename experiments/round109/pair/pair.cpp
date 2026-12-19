#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;
using V=vector<double>; using Z=complex<double>;
constexpr double K=.20890894205034952,C=12*(1+K),dt=.2,A=84.79318771573914,B=35.209983648649875,pi=3.141592653589793;
const double U[]={A,B,-B,-A,-A,-B,B,A};
struct Box{
 int n,M,N;
 vector<array<int,12>> edge;
 V w,p,lw,S,t,G,h,back;
 Box(int n):n(n),M(n*n*n),N(5*M),edge(N),w(N),p(N),lw(N),S(N),t(N),G(N),h(N),back(N){
  for(int i=0;i<N;i++){
   int j=i/5,z=i%5,x=j%n,y=j/n%n,v=j/n/n;
   auto id=[&](int a,int b,int c,int r){return 5*((a+n)%n+n*((b+n)%n+n*((c+n)%n)))+(r%5+5)%5;};
   auto& e=edge[i];int m=0;
   for(int d:{1,-1,5,-5}){
    e[m++]=id(x+d,y,v,z);e[m++]=id(x,y+d,v,z+d*x);e[m++]=id(x,y,v+d,z);
   }
  }
 }
 double L(const V& a,int i){
  auto &e=edge[i];
  return C*.5*a[i]-K*(a[e[0]]+a[e[1]]+a[e[2]]+a[e[3]]+a[e[4]]+a[e[5]])-
   (a[e[6]]+a[e[7]]+a[e[8]]+a[e[9]]+a[e[10]]+a[e[11]]);
 }
 double mean(const V& a,int j){return .2*(a[j]+a[j+1]+a[j+2]+a[j+3]+a[j+4]);}
 // Returns the positive polynomial sum S w Lw and its gradient G.
 double grad(const V& a){
  for(int j=0;j<N;j+=5){
   double u=mean(a,j);
   for(int i=j;i<j+5;i++){p[i]=u;w[i]=a[i]-u;}
  }
  double sum=0;
  for(int j=0;j<N;j+=5){
   double s=p[j]-L(p,j)/C,d=0;
   for(int i=j;i<j+5;i++){
    S[i]=s;lw[i]=L(w,i);t[i]=s*w[i];d+=w[i]*lw[i];
   }
   sum+=s*d;
   for(int i=j;i<j+5;i++)h[i]=.2*d;
  }
  for(int j=0;j<N;j+=5){
   double g=h[j]-L(h,j)/C;
   for(int i=j;i<j+5;i++)back[i]=S[i]*lw[i]+L(t,i);
   double y=mean(back,j);
   for(int i=j;i<j+5;i++)G[i]=g+back[i]-y;
  }
  return sum;
 }
 struct Launch {double v,re,im,cell[5];};
 void run(int id,int T,int d,double alpha,double beta,double phi,Launch one,Launch two){
  V a0(N),am(N),b0(N),bm(N),sig(N);vector<int> rx;
  Z multiplier[5];
  for(int k=0;k<5;k++)multiplier[k]=polar(.4,-4*pi*k/5);
  for(int i=0;i<N;i++){
   int j=i/5,z=i%5,x=j%n,y=j/n%n,u=j/n/n;
   double r2=pow(remainder(x,n),2)+pow(remainder(y,n),2),p=r2+pow(remainder(u-d,n),2),s=r2+pow(remainder(u,n),2);
   sig[i]=(x+y+u)%2?-1:1;
   auto set=[&](double R,double amp,int r,double ph,Launch l,double &a,double &b){
    if(R>36)return;
    double g=amp*l.cell[x%5]*exp(-.08*R),q=2*pi*r*z/5+ph;
    a=g*cos(q);b=g*(l.re*cos(q)-l.im*sin(q));
   };
   set(s,alpha,1,phi,one,a0[i],am[i]);set(p,beta,2,0,two,b0[i],bm[i]);
   if(p<=.65*.65/.04)rx.push_back(i);
  }
  auto det=[&](const V& x){
   Z z=0;for(int i:rx)z+=multiplier[i%5]*two.cell[(i/5)%5]*x[i];
   return z;
  };
  {
   V a=a0,ap=am,b=b0,bp=bm,m(N),mp(N),v(N),vp(N);
   for(int k=0;k<=T;k++){
    double fp=.2*log(abs(U[k%8]))-.8;
    double aa=0,bb=0,ov=0,leak=0,local=0,neutral=0;
    for(int i:rx){leak+=a[i]*a[i];local+=b[i]*b[i];neutral+=m[i];}
    for(int j=0;j<N;j+=5){
     double sa=0,sb=0,prod=0;
     for(int i=j;i<j+5;i++){
      sa+=a[i]*a[i];sb+=b[i]*b[i];prod+=a[i]*L(a,i);
     }
     aa+=sa;bb+=sb;ov+=sqrt(sa*sb);
     double f=m[j]-L(m,j)/C;
     for(int i=j;i<j+5;i++){h[i]=prod*.2;S[i]=f;t[i]=f*b[i];}
    }
    cout<<id<<" 0 0 0 "<<k<<" "<<det(b).real()<<" "<<det(b).imag()<<" "<<det(v).real()<<" "<<det(v).imag()<<" "<<ov/sqrt(aa*bb)<<" "<<sqrt(leak/aa)<<" "<<sqrt(local/bb)<<" "<<neutral/rx.size()<<"\n";
    for(int i=0;i<N;i++){
     auto step=[&](V& x,V& p,double f){p[i]=2*x[i]-p[i]+.04*(fp*x[i]-L(x,i)+f);};
     step(a,ap,0);step(b,bp,0);step(m,mp,h[i]-L(h,i)/C);step(v,vp,S[i]*L(b,i)+L(t,i));
    }
    swap(a,ap);swap(b,bp);swap(m,mp);swap(v,vp);
   }
  }
  for(int on:{0,1})for(int sign:{-1,1})for(int g:{-1,0,1}){
   V x(N),p(N);
   for(int i=0;i<N;i++){x[i]=on*a0[i]+sign*b0[i];p[i]=on*am[i]+sign*bm[i];}
   for(int k=0;k<=T;k++){
    Z z=det(x);
    cout<<id<<" "<<on<<" "<<sign<<" "<<g<<" "<<k<<" "<<z.real()<<" "<<z.imag()<<"\n";
    if(k==T)break;
    if(g)grad(x);
    double u=U[k%8],f=.2*log(abs(u))-.8;
    for(int i=0;i<N;i++){
     double a=x[i],bg=sig[i]*u;
     double nl=.2*((bg+a)*log1p(a/bg)-a);
     p[i]=2*a-p[i]+.04*(f*a-L(x,i)+nl+g*.001*G[i]);
    }
    swap(x,p);
   }
  }
  cout.flush();
 }
};
int main(){
 int id,n,T,d; double alpha,beta,phi;
 cout<<setprecision(17);
 while(cin>>id>>n>>T>>d>>alpha>>beta>>phi){
  Box::Launch x,y;
  for(auto v:{&x,&y}){cin>>v->v>>v->re>>v->im;for(auto& c:v->cell)cin>>c;}
  Box(n).run(id,T,d,alpha,beta,phi,x,y);
 }
}
