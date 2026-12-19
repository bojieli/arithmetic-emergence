#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <vector>
using namespace std;
using V=vector<double>;
const double pi=acos(-1.),delta=2*pi/5,k0=.20890894205034952;
const double e=2/(2+.04*(.2*log(84.79318771573914)-.8)),f=2-e;
const double E=(e*e+f*f)/2,Z=4/(1/(e*e)+1/(f*f)+2/(e*f)),D=E/Z,kappa=D*k0,c2=D*(1+k0);
constexpr int N=625;
int mod(int x){return (x%5+5)%5;}
int id(int x,int y,int w,int z){return (((mod(x)*5+mod(y))*5+mod(w))*5+mod(z));}
struct Model{
 int L,VOL,q;
 double dx,sc,g;
 vector<array<int,6>> adj;
 vector<array<int,2>> ax;
 V u,p,B,db,v1,v2,a,b,c,d;
 Model(int size,int twist):L(size),VOL(size*N),q(twist),dx(2*pi/L),sc(c2/(dx*dx)),
 adj(VOL),ax(VOL),u(VOL),p(VOL),B(VOL),db(VOL),v1(VOL),v2(VOL),a(VOL),b(VOL),c(VOL),d(VOL){
  for(int j=0;j<L;j++)for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++)for(int z=0;z<5;z++){
   int i=id(x,y,w,z),l=j*N;
   adj[i+l]={l+id(x+1,y,w,z),l+id(x-1,y,w,z),l+id(x,y+1,w,z+q*x),l+id(x,y-1,w,z-q*x),l+id(x,y,w+1,z),l+id(x,y,w-1,z)};
   ax[i+l]={(j==0?L-1:j-1)*N+i,(j==L-1?0:j+1)*N+i};
  }
 }
 void weight(const V&x){
  for(int i=0;i<VOL;i+=5){
   double s=(x[i]+x[i+1]+x[i+2]+x[i+3]+x[i+4])*.2;
   double r=e/sqrt(1+e*e*s*s),t=f/sqrt(1+f*f*s*s);
   double m=(e*e*r+f*f*t)*s/(2*E),mp=(r*r*r+t*t*t)/(2*E);
   for(int j=i;j<i+5;j++){B[j]=m;db[j]=mp;}
  }
 }
 void acc(const V&x,V&out){
  weight(x);
  for(int i=0;i<VOL;i+=5){
   double M=0;
   for(int j=i;j<i+5;j++){
    double s=0,h=x[j];
    for(int a:adj[j]){
     double t=h-x[a];s+=t*(1-g*(B[j]+B[a]));M+=t*t;
    }
    out[j]=-kappa*s+sc*(x[ax[j][0]]+x[ax[j][1]]-2*h);
   }
   double src=.1*g*kappa*db[i]*M;
   for(int j=i;j<i+5;j++)out[j]+=src;
  }
 }
 void step(double h){
  acc(u,a);
  for(int i=0;i<VOL;i++)v1[i]=u[i]+.5*h*p[i];
  acc(v1,b);
  for(int i=0;i<VOL;i++)v1[i]+=h*h*.25*a[i];
  acc(v1,c);
  for(int i=0;i<VOL;i++)v1[i]=u[i]+h*p[i]+h*h*.5*b[i];
  acc(v1,d);
  for(int i=0;i<VOL;i++){
   u[i]+=h*p[i]+h*h*(a[i]+b[i]+c[i])/6;
   p[i]+=h*(a[i]+2*b[i]+2*c[i]+d[i])/6;
  }
 }
 void sample(){
  weight(u);
  for(int h=0;h<L;h++){
   double K=0,G=0,F=0,M=0;
   for(int i=h*N;i<(h+1)*N;i++){
    double x=u[i],y=p[i],l=u[ax[i][0]],r=u[ax[i][1]];
    K+=y*y/2;
    G+=.25*sc*((x-l)*(x-l)+(x-r)*(x-r));
    F-=c2*y*(r-l)/(2*dx);
    for(int j:adj[i])M+=kappa*(.25-.5*g*B[i])*(x-u[j])*(x-u[j]);
   }
   double v[4]={K/N,G/N,M/N,F/N};
   fwrite(v,8,4,stdout);
  }
 }
 void check(){
  g=.001;
  for(int i=0;i<VOL;i++){u[i]=.15*cos(.43*i)+.07*sin(.52*i);p[i]=.3+sin(i*1.15);}
  auto energy=[&](double h){
   for(int i=0;i<VOL;i++)v1[i]=u[i]+h*p[i];
   weight(v1);
   long double a=0;
   for(int i=0;i<VOL;i++){
    for(int m=0;m<6;m+=2){
     int j=adj[i][m];double l=v1[i]-v1[j];
     a+=.5*kappa*(1-g*(B[i]+B[j]))*l*l;
    }
    double l=v1[i]-v1[ax[i][1]];
    a+=.5*sc*l*l;
   }
   return a;
  };
  acc(u,v2);long double ref=0;
  for(int i=0;i<VOL;i++)ref-=v2[i]*p[i];
  for(double h:{.001,.0001,.00001}){
   long double fd=(energy(h)-energy(-h))/(2*h);
   printf("%g %.15g %.15g %.8g\n",h,double(ref),double(fd),double(abs(fd/ref-1)));
  }
 }
 void run(int A,int B,int shift,double gamma,double marker,int n){
  g=gamma;
  for(int j=0;j<L;j++)for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++)for(int z=0;z<5;z++){
   int i=j*N+id(x,y,w,z);
   double env=L==1?1.:1+.25*cos(dx*j);
   u[i]=.1*env*((x==A&&y==0)*cos(delta*z)+(y==B)*cos(delta*mod(z+w)))+marker*cos(delta*mod(w+shift));
   p[i]=0;
  }
  for(int t=0;t<=4*n;t++){
   if(t==0||t==n||t==2*n||t==4*n)sample();
   if(t<4*n)step(.4/n);
  }
 }
};
int main(int argc,char** argv){
 if(argc>1){Model m(7,1);m.check();return 0;}
 int L,q,size;
 while(scanf("%d%d%d",&L,&q,&size)==3){
  Model m(L,q);
  for(int i=0;i<size;i++){
   int a,b,k,n;double g,mu;
   if(scanf("%d%d%d%lf%lf%d",&a,&b,&k,&g,&mu,&n)!=6)return 1;
   m.run(a,b,k,g,mu,n);
  }
 }
}
