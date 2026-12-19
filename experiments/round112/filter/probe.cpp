#include <vector>
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <array>
using namespace std;
using V=vector<double>;
constexpr double K=.20890894205034952,C=12*(1+K),A=84.79318771573914;
struct Model{
 int N,n,kind;double g,Q;
 vector<array<int,12>> links;
 V w,s,v,m,l,u,p,a,b,c,d,f;
 Model(int length,int type,double gamma):N(length),n(100*N),kind(type),g(gamma),links(n),w(n),s(n),v(n),m(n),l(n),u(n),p(n),a(n),b(n),c(n),d(n),f(n){
  auto idx=[=](int x,int y,int j,int z){return (((j+N)%N*10+(x+10)%10)*2+(y+6)%2)*5+(z+100)%5;};
  for(int j=0;j<N;j++)for(int x=0;x<10;x++)for(int y=0;y<2;y++)for(int z=0;z<5;z++){
   auto &r=links[idx(x,y,j,z)];int k=0;
   for(int h:{1,-1,5,-5}){
    r[k++]=idx(x+h,y,j,z);r[k++]=idx(x,y+h,j,z+h*x);r[k++]=idx(x,y,j+h,z);
   }
  }
 }
 void lap(const V&x,V&y){
  for(int i=0;i<n;i++){double r=0,t=0;auto &edge=links[i];
   for(int j=0;j<6;j++){r+=x[i]-x[edge[j]];t+=x[i]-x[edge[j+6]];}
   y[i]=K*r+t;
  }
 }
 void avg(const V&x,V&y){
  for(int i=0;i<n;i+=5){double r=0;for(int j=i;j<i+5;j++)r+=x[j];for(int j=i;j<i+5;j++)y[j]=r*.2;}
 }
 void filtr(const V&x,V&y){
  if(kind==0||kind==3){y=x;return;}
  lap(x,a);
  if(kind==1){for(int i=0;i<n;i++)y[i]=x[i]-a[i]/C;return;}
  lap(a,b);lap(b,a);
  for(int i=0;i<n;i++)y[i]=x[i]+(2*a[i]/C-3*b[i])/(C*C);
 }
 double force(){
  avg(u,c);lap(c,d);
  for(int i=0;i<n;i++){w[i]=u[i]-c[i];s[i]=c[i]-d[i]/C;}
  filtr(w,v);lap(v,l);
  for(int i=0;i<n;i++)c[i]=s[i]*v[i];
  lap(c,d);
  double pot=0;Q=0;
  for(int i=0;i<n;i++){
   double r=kind==3?g*d[i]:0.;
   pot-=g*c[i]*(l[i]-.5*r);
   m[i]=v[i]*(l[i]-r);
   c[i]=s[i]*(l[i]-r)+d[i];
   Q+=m[i];
  }
  avg(m,d);lap(d,l);filtr(c,f);avg(f,a);
  for(int i=0;i<n;i++)f[i]=g*(d[i]-l[i]/C+f[i]-a[i]);
  return pot;
 }
 void check(){
  V dx(n);
  for(int i=0;i<n;i++){u[i]=10*sin(.327*i)+4*cos(.182*i);dx[i]=sin(.327*i)+.42*cos(.56*i);}
  force();double dot=0;for(int i=0;i<n;i++)dot+=f[i]*dx[i];
  auto trial=[&](double x){for(int i=0;i<n;i++)u[i]+=x*dx[i];return force();};
  double h=.0005,y=trial(h),z=trial(-2*h);
  printf("check %d %.15g %.15g %.15g\n",kind,dot,(z-y)/(2*h),abs(dot-(z-y)/(2*h))/abs(dot));
 }
 void run(double amp,int T){
  double cell[5]={1,.483223994571686,.1348099941782089,.1348099941782089,.483223994571686};
  for(int i=0;i<n;i++){
   int z=i%5,j=i/100-N/2,x=i/10%10,y=i/5%2;
   double a=.16*j+2*acos(-1.)*z/5,sgn=(x+y+j)%2?-1.:1.,q=.2*j;
   u[i]=sgn*(A+amp*cell[x%5]*exp(-q*q/180.5)*cos(a));
   q-=.2*.21112329663974805;
   p[i]=sgn*(A+amp*cell[x%5]*exp(-q*q/180.5)*(.6949798330680618*cos(a)-.7190292286330812*sin(a)));
  }
  for(int t=0;t<=T;t++){
   force();lap(u,b);
   double pk=0,mean=0,q=0;
   for(int i=0;i<n;i++){
    double x=u[i];pk=max(pk,abs(x));mean+=x;q+=w[i]*w[i];
    p[i]=2*x-p[i]+.04*(x*(.1*log(max(x*x,1.e-100))-1)-b[i]+f[i]);
   }
   printf("%d %.17g %.17g %.17g %.17g\n",t,pk,mean/n,Q/n,q/n);
   if(pk>1.e6)break;
   u.swap(p);
  }
 }
};
int main(int argc,char**argv){
 if(argc==1){for(int k=0;k<4;k++)Model(20,k,.001).check();return 0;}
 Model(atoi(argv[1]),atoi(argv[2]),atof(argv[3])).run(atof(argv[4]),atoi(argv[5]));
}
