#include <array>
#include <algorithm>
#include <cmath>
#include <vector>
#include <cstdio>
using namespace std;
using V=vector<double>;
constexpr int X=10,Y=10,W=20,M=5*X*Y*W;
constexpr double K=.20890894205034952,C=12*(1+K),A=84.79318771573914;
array<array<int,12>,M> nb;
array<double,12> wt;
int ix(int x,int y,int w,int z){return ((((x+X)%X)*Y+(y+Y)%Y)*W+(w+W)%W)*5+(z+100)%5;}
V L(const V&x){
 V y(M);
 for(int i=0;i<M;i++)for(int k=0;k<12;k++)y[i]+=wt[k]*(x[i]-x[nb[i][k]]);
 return y;
}
V P(const V&x){
 V y(M);
 for(int i=0;i<M;i+=5){
  double s=0;
  for(int j=0;j<5;j++)s+=x[i+j];
  for(int j=0;j<5;j++)y[i+j]=s/5;
 }
 return y;
}
V T(const V&x){
 V p=P(x),q=L(p);
 for(int i=0;i<M;i++)p[i]-=q[i]/C;
 return p;
}
V step(const V&u,const V&v,double gamma){
 V p=P(u),w(M),a(M),b(M),s=T(u),y=L(u);
 for(int i=0;i<M;i++)w[i]=u[i]-p[i];
 V l=L(w);
 for(int i=0;i<M;i++){a[i]=w[i]*l[i];b[i]=w[i]*s[i];}
 V c=T(a),d=L(b);
 for(int i=0;i<M;i++){
  double f=u[i]*(.1*log(max(1.e-100,u[i]*u[i]))-1);
  y[i]=2*u[i]-v[i]+.04*(f-y[i]+gamma*(c[i]+s[i]*l[i]+d[i]));
 }
 return y;
}
int main(){
 V sigma(M);
 for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int w=0;w<W;w++)for(int z=0;z<5;z++){
  int i=ix(x,y,w,z),k=0;
  sigma[i]=((x+y+w)%2)?-1:1;
  for(int d:{-5,-1,1,5}){
   wt[k]=wt[k+1]=wt[k+2]=(abs(d)==5?1:K);
   nb[i][k++]=ix(x+d,y,w,z);
   nb[i][k++]=ix(x,y+d,w,z+x*d);
   nb[i][k++]=ix(x,y,w+d,z);
  }
 }
 for(int r:{1,2})for(int mode:{0,1}){
  double q=mode*2*acos(-1.)/W;
  V a(5,1.),b(5);
  for(int it=0;it<200;it++){
   for(int x=0;x<5;x++)b[x]=(4+2*cos(2*acos(-1.)*r*x/5))*a[x]+a[(x+1)%5]+a[(x+4)%5];
   for(int x=0;x<5;x++)a[x]=b[x]/b[0];
  }
  double lam=K*(8-b[0])+4*K*pow(sin(q/2),2)+4*pow(sin(5*q/2),2);
  V f(M);
  for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int w=0;w<W;w++)for(int z=0;z<5;z++)f[ix(x,y,w,z)]=a[x%5]*cos(q*w+2*acos(-1.)*r*z/5);
  for(double eps:{.001,.0001})for(double mu:{-.04,.04})for(double gamma:{0.,.001}){
   V u(M),v(M),m(M),n(M);
   for(int i=0;i<M;i++){
    u[i]=v[i]=sigma[i]*A+mu+eps*f[i];
    m[i]=n[i]=sigma[i]*A+mu-eps*f[i];
   }
   double x=1,y=1,g=0,j=0,s=mu,t=mu,o=A,p=A,err=0,unmod=0;
   for(int k=1;k<=32;k++){
    V ua=step(u,v,gamma),ma=step(m,n,gamma);v.swap(u);u.swap(ua);n.swap(m);m.swap(ma);
    double l=.2*log(abs(s+o))-.8,h=.2*log(abs(s-o))-.8;
    double a=(l+h)/2,d=(l-h)/2;
    double z=2*x-y+.04*((a-lam+2*gamma*s*lam)*x+d*g);
    double w=2*g-j+.04*((a-C+lam+2*gamma*s*(C-lam))*g+d*x);
    double fa=(s+o)*(l-.2),fb=(s-o)*(h-.2);
    double ss=2*s-t+.02*(fa+fb),oo=2*o-p+.04*((fa-fb)/2-C*o);
    p=o;o=oo;t=s;s=ss;
    y=x;x=z;j=g;g=w;
    for(int i=0;i<M;i++)err=max(err,abs((u[i]-m[i])/(2*eps)-f[i]*(x+sigma[i]*g)));
   }
   printf("%d %d %.8g %.8g %.8g %.16g %.16g %.16g\n",r,mode,eps,mu,gamma,lam,err,x);
  }
 }
}
