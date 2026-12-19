#include <vector>
#include <cmath>
#include <algorithm>
#include <iomanip>
#include <iostream>
using namespace std;
struct V{
 double a,b,c;
 V operator+(V o)const{return{a+o.a,b+o.b,c+o.c};}
 V operator-(V o)const{return{a-o.a,b-o.b,c-o.c};}
 V operator*(double x)const{return{a*x,b*x,c*x};}
 double dot(V o)const{return a*o.a+b*o.b+c*o.c;}
 V cross(V o)const{return{b*o.c-c*o.b,c*o.a-a*o.c,a*o.b-b*o.a};}
 double sq()const{return dot(*this);}
 V mirror()const{return{a,-b,c};}
};
struct U{
 V n,t;
 U operator+(U o)const{return{n+o.n,t+o.t};}
 U operator-(U o)const{return{n-o.n,t-o.t};}
 U operator*(double x)const{return{n*x,t*x};}
};
using Array=vector<U>;
inline V proj(V a,V n){return a-n*n.dot(a);}
inline V B(V u,V v){return v*u.sq()-u*u.dot(v);}
inline V D(V u,V w,V v){return v*(2*u.dot(w))-w*u.dot(v)-u*w.dot(v);}
inline V mix(V u,V w,V v){return v*u.dot(w)+u*v.dot(w)-w*(2*u.dot(v));}
inline U unit(U y){V a=y.n*(1/sqrt(y.n.sq()));return{a,proj(y.t,a)};}
int main(){
 int g,m,T,H,W,N;double v,A;
 cin>>g>>m>>T>>H>>W>>N>>v>>A;
 double h=1./g,G=1/sqrt(1-v*v),dt=1./m,o;cin>>o;
 vector<double> f(N+2),mode(N+2);
 for(int i=0;i<=N;i++)cin>>f[i+1]>>mode[i+1];
 f[0]=2*M_PI-f[2];mode[0]=-mode[2];
 auto interp=[](const vector<double>& a,double r){
   double q=160*r;int i=int(q);double s=q-i;
   if(i+3>=(int)a.size())return pair<double,double>{0,0};
   double p=a[i+1],d=(a[i+2]-a[i])*.5,b=(a[i+2]+a[i])*.5-p,c=(a[i+3]-3*a[i+2]+3*p-a[i])/6;
   return pair<double,double>{p+s*(d+s*b+(s*s-1)*c),160*(d+2*s*b+(3*s*s-1)*c)};
 };
 int R=H*g,Z=2*W*g,P=Z+4,L=(R+4)*P;
 Array u(L,{{1,0,0},{0,0,0}}),y(u),s(u),k(L);
 auto slot=[&](int i,int j){return (i+2)*P+2+j;};
 for(int i=0;i<R;i++)for(int j=0;j<Z;j++){
   double r=(i+.5)*h,z=G*((j+.5)*h-W+v*T/2),d=hypot(r,z);
   auto [a,b]=interp(f,d);auto [c,e]=interp(mode,d);
   double tau=-v*z,co=cos(o*tau),si=sin(o*tau),a0=a+A*c*co;
   double at=-G*A*c*o*si-G*v*z/d*(b+A*e*co);
   double X=r/d,Y=z/d,st=sin(a0),ct=cos(a0);
   u[slot(i,j)]={{ct,st*X,st*Y},{-st*at,ct*at*X+G*v*X*Y*st/d,ct*at*Y-G*v*X*X*st/d}};
 }
 auto evaluate=[&](Array& x,bool record,int tick){
  for(int j=0;j<Z;j++)for(int i=0;i<2;i++){
   U w=x[slot(i,j)];x[slot(-1-i,j)]={w.n.mirror(),w.t.mirror()};
  }
  double E=0,Q=0,X=0,Pz=0,Cerr=0;
  for(int i=0;i<R;i++){
   double rho=(i+.5)*h,ir=1/rho;
   for(int j=0;j<Z;j++){
    int l=slot(i,j);
    auto a=[&](int r,int z){return x[l+P*r+z].n;};
    auto first=[&](int q){return ((x[l+q]-x[l-q])*8-(x[l+2*q]-x[l-2*q]))*(g/12.);};
    auto second=[&](int q){return ((x[l+q].n+x[l-q].n)*16-(x[l+2*q].n+x[l-2*q].n)-x[l].n*30)*(g*g/12.);};
    auto cross=[&](int q){return a(q,q)+a(-q,-q)-a(q,-q)-a(-q,q);};
    U p=first(P),d=first(1);V n=x[l].n,t=x[l].t;
    V r=proj(p.n,n),z=proj(d.n,n);
    double a0=n.b*ir,A0=1+a0*a0,rr=r.sq(),zz=z.sq(),tt=t.sq(),rz=r.dot(z);
    if(record){
       double degree=-n.dot(r.cross(z))*a0;
       double area=rho*h*h;
       E+=area*(.5*(A0*(tt+rr+zz)+rr*zz-rz*rz+t.cross(r).sq()+t.cross(z).sq()+a0*a0)+4*(1-n.a));
       Pz-=area*t.dot(z*A0+B(r,z));
       Q+=area*degree;X+=area*degree*((j+.5)*h-W);
       Cerr=max(Cerr,abs(n.sq()-1));continue;
    }
    V rr2=second(P),zz2=second(1),rz2=(cross(1)*16-cross(2))*(g*g/48.);
    V F=V{4,(tt-rr-zz-1)*a0*ir,0}
        +(r*(r.b-a0)+z*z.b-t*t.b)*(2*a0*ir)
        +(rr2+zz2)*A0+B(z,rr2)+B(r,zz2)-B(t,rr2+zz2)
        +mix(z,rz2,r)-mix(t,p.t,r)-mix(t,d.t,z)
        +(r*A0+B(z,r)-B(t,r))*ir;
    double det=A0*(A0+rr+zz)+rr*zz-rz*rz;
    V acc=proj((F*A0+r*r.dot(F)+z*z.dot(F))*(1/det),n)-n*tt;
    k[l]={t,acc};
   }
  }
  if(record){
    double center=X/Q;
    auto sample=[&](double r,double z){
      double w=r*g-.5,x0=(z+W)*g-.5;int a=floor(w),b=floor(x0);
      if(b<1||b+2>=Z)return NAN*1.;
      auto cubic=[](double a,double b,double c,double d,double t){return b+t*((c-a)/2+t*((a+c)/2-b)+(t*t-1)*(d-3*c+3*b-a)/6);};
      double f[4];for(int i=-1;i<=2;i++){int l=slot(a+i,b);f[i+1]=cubic(x[l-1].n.a,x[l].n.a,x[l+1].n.a,x[l+2].n.a,x0-b);}
      return cubic(f[0],f[1],f[2],f[3],w-a);
    };
    cout<<setprecision(14)<<tick*dt<<" "<<2*M_PI*E<<" "<<2*M_PI*Pz<<" "<<Q/M_PI<<" "<<center<<" "<<sample(.75,center)<<" "<<Cerr<<"\n";
  }
 };
 for(int time=0;time<=T*m;time++){
    if(time%(m/16)==0)evaluate(u,true,time);
    if(time==T*m)break;
    for(int stage=0;stage<4;stage++){
       evaluate(stage?y:u,false,time);
       double w=dt*(stage==0||stage==3?1:2)/6,b=dt*(stage==2?1:.5);
       for(int i=0;i<R;i++)for(int j=0;j<Z;j++){
         int l=slot(i,j);
         s[l]=(stage?s[l]:u[l])+k[l]*w;
         if(stage<3)y[l]=unit(u[l]+k[l]*b);else s[l]=unit(s[l]);
       }
    }
    u.swap(s);
 }
}
