#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Z=complex<double>;
using R=vector<double>;
using Q=vector<Z>;
constexpr double h=.2,h2=.04,K0=.20890894205034952,C=12*(1+K0),A=84.79318771573914,B=35.209983648649875;
double fp(int t){return -.8+.2*log((t%4==1||t%4==2)?B:A);}
double soft(int t){return t%4==1||t%4==2?1+h2*fp(0):1.;}
template<class T> struct Field{
 vector<T> a,p;
 Field(int N):a(N),p(N){}
 void next(){a.swap(p);}
};
struct Edge{int j;Z rot;double w;};
struct Cell{array<Edge,12> edge;int f,b;double y;};
double width_s=3.,kappa=1.;
struct Grid{
 int ref,n,N,d,t0,t1;
 double eps,K,H;
 R profile; vector<Cell> G;
 Z prev;
 Grid(int ref,int L):ref(ref),n(L*5*ref),N(n*5),d(100*ref),t0(200*ref),t1(300*ref),eps(1./ref),K(K0*eps*eps),H(1+K0-K),profile(5,1.),G(N){
  double peak=0;
  for(int i=0;i<400;i++){
   auto old=profile;
   for(int x=0;x<5;x++)profile[x]=old[(x+4)%5]+old[(x+1)%5]+(4+2*cos(2*M_PI*x/5))*old[x];
   peak=profile[0];
   for(auto& u:profile)u/=peak;
  }
  double l=K*(8-peak),a=1,b=0,c=0,r=1;
  for(int i=0;i<4;i++){double f=2+h2*(fp(i)-l),na=f*a-c,nb=f*b-r;c=a;r=b;a=na;b=nb;}
  double th=acos(.5*(a+r));prev=(polar(1.,-th)-a)/b;
  for(int i=0;i<N;i++){
   auto &u=G[i];int j=i/5,x=i%5;
   u.f=i+25<N?i+25:i+25-N;
   u.b=i>=25?i-25:i-25+N;
   u.y=2*cos(2*M_PI*x/5);
   int t=0;
   for(int s:{1,-1,4,-4}){
    double w=K*(abs(s)==1?.8:.2);
    u.edge[t++]={5*j+(x+s+5)%5,1.,w};
    u.edge[t++]={5*((j+s+n)%n)+x,1.,w};
    u.edge[t++]={i,polar(1.,2*M_PI*((s*x+25)%5)/5),w};
   }
  }
 }
 template<class T>T lap(const vector<T>& q,int i)const{
  auto &u=G[i];auto &e=u.edge;
  double y=is_same_v<T,Z>?u.y:2.;
  return K*((6.-y)*q[i]-q[e[0].j]-q[e[1].j]-q[e[3].j]-q[e[4].j])+H*(2.*q[i]-q[u.f]-q[u.b]);
 }
 double P(const R& q,int i)const{return q[i]-lap(q,i)/C;}
 double envelope(int i,int center,double width)const{
  double t=abs((i/5-center+n+n/2)%n-n/2)*h*eps/width;
  return t>=3?0.:exp(-.5*t*t)*(t>2.5?.5+.5*cos(2*M_PI*(t-2.5)):1.);
 }
 void source(Field<Z>& c)const{
  for(int i=0;i<N;i++){c.a[i]=.05*envelope(i,0,12)*profile[i%5];c.p[i]=prev*c.a[i];}
 }
 void pulse(Field<double>& q,double val)const{
  for(int i=0;i<N;i++){
   double u=val*envelope(i,n-d,width_s);
   q.a[i]+=u;q.p[i]+=u;
  }
 }
 double read(const Field<double>& q,int t)const{
  double s=0;
  for(int x=0;x<5;x++)s+=q.a[5*d+x];
  return .2*s/soft(t);
 }
 template<class T>void update(Field<T>& q,int i,double f,T force)const{
  q.p[i]=2.*q.a[i]-q.p[i]+h2*(f*q.a[i]-lap(q.a,i)+force);
 }
 void born()const{
  Field<Z>X(N),Y(N);source(X);
  Field<double> U(N),B(N),V(N),Zout(N),J(N);
  R S(N),W(N),b(N),v(N),z(N),j(N);
  for(int t=0;t<=t0+t1;t++){
   bool active=t>=t0;
   if(t==t0)pulse(U,1.);
   if(active)printf("%d %.17g %.17g %.17g %.17g %.17g\n",t-t0,read(U,t),read(B,t),read(V,t),read(Zout,t),read(J,t));
   if(t==t0+t1)break;
   double f=fp(t);
   if(active)for(int i=0;i<N;i++){S[i]=P(B.a,i);W[i]=P(U.a,i);}
   for(int i=0;i<N;i++){
    double g=0,m=0,l=0;Z y=0.;
    for(auto &e:G[i].edge){
     int j=e.j;double w=e.w;
     Z a=X.a[i]-e.rot*X.a[j];
     g+=.25*w*norm(a);
     if(active){
      y+=w*(W[i]+W[j])*a;
      m+=w*((S[i]+S[j])*(W[i]-W[j])+(W[i]+W[j])*(S[i]-S[j])+(S[i]-S[j])*(W[i]-W[j]));
      l+=.5*w*real(conj(a)*(Y.a[i]-e.rot*Y.a[j]));
     }
    }
    b[i]=g;v[i]=m;z[i]=l;j[i]=-3*S[i]*W[i]*g;
    update(X,i,f,Z(0));
    if(active)update(Y,i,f,y);
   }
   for(int i=0;i<N;i++){
    update(B,i,f,P(b,i));
    if(active){
     update(U,i,f,0.);
     update(V,i,f,P(v,i));update(Zout,i,f,P(z,i));update(J,i,f,P(j,i));
    }
   }
   B.next();X.next();
   if(active){U.next();V.next();Zout.next();J.next();Y.next();}
  }
 }
 void exact(double gamma,double signal)const{
  Field<Z>c(N);source(c);
  Field<double> q(N);
  R S(N),b(N),rhs(N);
  for(int t=0;t<=t0+t1;t++){
   if(t==t0)pulse(q,signal);
   if(t>=t0)printf("%d %.17g\n",t-t0,read(q,t));
   if(t==t0+t1)break;
   double f=fp(t);
   for(int i=0;i<N;i++){S[i]=P(q.a,i);b[i]=kappa<0?tanh(S[i]):S[i]/sqrt(1+kappa*S[i]*S[i]);}
   for(int i=0;i<N;i++){
    double M=0,F=0;Z y=0.;
    for(auto &e:G[i].edge){
     int j=e.j;
     double w=e.w,r=S[i]-S[j],weight=w*(b[i]+b[j]);
     Z h=c.a[i]-e.rot*c.a[j];
     M+=.5*w*(r*r+.5*norm(h));
     F+=weight*r;
     y+=weight*h;
    }
    update(c,i,f,gamma*y);
    double db=kappa<0?1-b[i]*b[i]:pow(1-kappa*b[i]*b[i],1.5),s=S[i];
    rhs[i]=gamma*(F+db*M)-eps*eps*eps*eps*s*s*s*s*s;
   }
   for(int i=0;i<N;i++)update(q,i,f,P(rhs,i));
   q.next();c.next();
  }
 }
};
int main(int argc,char**argv){
 if(argc!=7)return 1;
 width_s=atof(argv[5]);kappa=atof(argv[6]);
 Grid G(atoi(argv[1]),atoi(argv[2]));
 if(atof(argv[3])<0)G.born();else G.exact(atof(argv[3]),atof(argv[4]));
}
