#include <array>
#include <algorithm>
#include <vector>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <cassert>
using namespace std;
using D=long double;using V=vector<D>;
constexpr D root=1.4142135623730950488016887242097L;
struct Profile{
 V r,a,b;D N,k0,mu0,E;
 bool read(istream&f){int size;if(!(f>>N>>size>>mu0>>k0>>E))return false;
  r.resize(size);a.resize(size);b.resize(size);
  for(int i=0;i<size;i++){f>>r[i]>>a[i]>>b[i];assert(f.good());}
  return true;}
 D interp(D x,V& z){int i=int(upper_bound(r.begin(),r.end(),x)-r.begin())-1;assert(i>=1&&i+2<int(z.size()));
  D t=logl(x/r[i])/.005L;
  return -z[i-1]*t*(t-1)*(t-2)/6+z[i]*(t+1)*(t-1)*(t-2)/2-z[i+1]*(t+1)*t*(t-2)/2+z[i+2]*(t+1)*t*(t-1)/6;}
};
struct Mode{V x,y;explicit Mode(int n):x(n+1),y(n+1){}};
struct Model{
 int n,R;D h,k,beta,mu;V u,v,diag,diag2,off;int fixed=0;
 Model(int radius,D spacing,Profile&p):n(lround(radius/spacing)),R(radius),h(spacing),k(1/(h*h)),beta(powl(p.N,6)),mu(p.mu0),u(n+1),v(n+1),diag(n+1),diag2(n+1),off(n+1){
  for(int i=1;i<=n;i++){D r=i*h;u[i]=i==n?0:r*p.interp(r,p.a);v[i]=r*p.interp(r,p.b);}
 }
 D dot(const V&a,const V&b){D t=0;for(int j=1;j<=n;j++)t+=a[j]*b[j]*(j==n?.5L:1);return t*h;}
 D dot(const Mode&a,const Mode&b){return dot(a.x,b.x)+dot(a.y,b.y);}
 void setup(int l){
  for(int j=1;j<=n;j++){
   D r=h*j,w=j==n?.5L:1,centr=l*(l+1)/(r*r),phi=v[j]/r;
   diag[j]=j==n?2*k:2*k-phi-mu+centr;
   diag2[j]=j==n&&fixed?2*k:w*(2*k+5*beta*phi*phi*phi*phi+centr)+(j==n?l/(R*h):0);
   off[j]=-root*u[j]/r;
  }
 }
 Mode solve(Mode src,D shift=0){
  V a(n+1),b(n+1),d(n+1);
  for(int j=1;j<=n;j++){
   D link=j==n?0:k,link2=j==n&&fixed?0:k,w=j==n?.5L:1;
   D x=diag[j]-shift*w-link*link*a[j-1], y=off[j]-link*link2*b[j-1], z=diag2[j]-shift*w-link2*link2*d[j-1];
   D r=src.x[j]+link*src.x[j-1],s=src.y[j]+link2*src.y[j-1];
   D det=x*z-y*y;a[j]=z/det;b[j]=-y/det;d[j]=x/det;
   src.x[j]=a[j]*r+b[j]*s;src.y[j]=b[j]*r+d[j]*s;
  }
  for(int j=n-1;j>0;j--){
   D x=j==n-1?0:k*src.x[j+1],y=j==n-1&&fixed?0:k*src.y[j+1];
   src.x[j]+=a[j]*x+b[j]*y;src.y[j]+=b[j]*x+d[j]*y;
  }
  return src;
 }
 D slope=0,err=0;
 void newton(){
  for(int step=0;step<10;step++){
   setup(0);Mode rhs(n),src(n);err=0;
   for(int i=1;i<=n;i++){
    D phi=v[i]/(h*i),a=u[i]/(h*i);
    rhs.x[i]=i==n?0:k*(u[i+1]-2*u[i]+u[i-1])+(mu+phi)*u[i];
    rhs.y[i]=(k*((i==n?v[i]:v[i+1])-2*v[i]+v[i-1])+(i==n?.5L:1)*(u[i]*a-beta*v[i]*phi*phi*phi*phi))/root;
    src.x[i]=u[i];err=max(err,max(fabsl(rhs.x[i]),fabsl(rhs.y[i])));
   }
   err=max(err,fabsl(1-dot(u,u)));Mode B=solve(src);slope=2*dot(B.x,u);
   if(err<3e-12L)return;
   Mode A=solve(rhs);D dm=(1-dot(u,u)-2*dot(A.x,u))/slope;
   for(int j=1;j<=n;j++){u[j]+=A.x[j]+dm*B.x[j];v[j]+=root*(A.y[j]+dm*B.y[j]);}
   mu+=dm;
  }
  assert(false);
 }
 // inertia for static H-shift, scalar phase L-shift or dynamical H-omega² diag(L^-1,c^-2)
 int count(D shift,int c=0){
  if(c<0){int neg=0;D d=0;for(int i=1;i<n;i++){d=diag[i]-shift-(i==1?0:k*k/d);neg+=d<0;}return neg;}
  int neg=0;D A=0,B=0,C=0,E=0,F=0,G=0;
  D sig=shift>=0?1:-1,g=c?sqrtl(fabsl(shift)):0;
  for(int i=1;i<=n;i++){
   D l=i==n?0:k,m=i==n&&fixed?0:k,w=i==n?.5L:1;
   D a=diag[i]-l*l*A-(c?0:shift*w),b=off[i]-l*m*B,d=diag2[i]-m*m*C-(c?shift*w/(c*c):shift*w);
   D e=g-sig*l*l*E,f=-sig*l*m*F,z=(c?sig*diag[i]:1)-l*l*G;
   D a2=d-b*b/a,a3=c?(z-e*e/a-(f-b*e/a)*(f-b*e/a)/a2):1;
   neg+=(a<0)+(a2<0)+(a3<0);
   if(c){
    D inv=1/(a*a2*a3);
    A=(d*z-f*f)*inv; B=(e*f-b*z)*inv; C=(a*z-e*e)*inv;
    E=(b*f-e*d)*inv; F=(b*e-a*f)*inv; G=(a*d-b*b)*inv;
   }else{
    D inv=1/(a*d-b*b);A=d*inv;B=-b*inv;C=a*inv;
   }
  }
  return neg-((c&&shift<0)?n:0);
 }
 D bottom(int c=0,int index=0){
  D a=-1,b=1;assert(count(a,c)<=index&&count(b,c)>index);
  for(int i=0;i<53;i++){D mid=(a+b)/2;if(count(mid,c)>index)b=mid;else a=mid;}
  return (a+b)/2;
 }
 Mode translation(){
  Mode f(n);
  for(int i=1;i<=n;i++){
   auto diff=[&](V& x){
    if(i==n)return fixed?D(0):-x[i]/R;
    return ((i>=2&&i+2<=n)?(8*(x[i+1]-x[i-1])-(x[i+2]-x[i-2]))/(12*h):(x[i+1]-x[i-1])/(2*h))-x[i]/(i*h);};
   f.x[i]=-diff(u);f.y[i]=-diff(v)/root;
  }
  return f;
 }
 D projection(D eigen){
  Mode f=translation(),a=f;a.y[n]*=.5L;
  Mode b=solve(a,eigen-1e-9L);
  return dot(b,f)*dot(b,f)/(dot(f,f)*dot(b,b));
 }
};
int main(){
 ifstream f("../../round126/dynamic/profiles.txt");Profile p;
 cout<<setprecision(12)<<"N R h fixed ell mu residual slope mono phase lowest negatives second projection omega2_c1 omega2_c4\n";
 while(p.read(f))for(int R:{160,80,320,640})for(D h:{.4L,.2L,.1L,.05L,.025L}){
  if(R!=160&&h!=.1L)continue;
  Model w(R,h,p);w.newton();
  int mono=0;
  for(int i=2;i<w.n;i++)if(w.u[i]/i>w.u[i-1]/(i-1)+1e-15L||w.v[i]/i>w.v[i-1]/(i-1)+1e-15L||w.u[i]<-1e-15L||w.v[i]<0)mono++;
  for(int fix:{0,1}){
   if(fix&&h!=.1L)continue;w.fixed=fix;
   for(int l:{0,1,2,4}){
    if(fix&&l!=1&&l!=2)continue;
    w.setup(l);
    D lambda=w.bottom();
    cout<<p.N<<" "<<R<<" "<<h<<" "<<fix<<" "<<l<<" "<<w.mu<<" "<<w.err<<" "<<w.slope<<" "<<mono<<" "<<w.bottom(-1)<<" "<<lambda<<" "<<w.count(0)<<" "<<(l<2?w.bottom(0,1):0)<<" "<<(l==1?w.projection(lambda):0)<<" "<<(l?w.bottom(1):0)<<" "<<(l?w.bottom(4):0)<<endl;
   }
  }
 }
 return 0;
}
