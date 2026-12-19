#include <vector>
#include <array>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <cmath>
using namespace std;
using V=vector<double>;
using Z=complex<double>;
constexpr double K0=.20890894205034952,C=12*(1+K0);
const double tau=2*acos(-1.),delta=tau/5;
double slope(int n){return .2*log((n%4==0||n%4==3)?84.79318771573914:35.209983648649875)-.8;}
int mod(int x,int p){return (x%p+p)%p;}
struct Graph{
 int X,Y,W,P,VOL,q;
 vector<array<int,18>> adj;
 vector<Z> psi;
 V u,p,m,s,v,bs,J,r,pu,M;
 double norm2=0;
 Graph(int big,int n,int twist):X(big?50:5),Y(big?10:5),W(n),P(big?25:5),VOL(X*Y*W*P),q(twist),
  adj(VOL),psi(VOL),u(VOL),p(VOL),m(VOL),s(VOL),v(VOL),bs(VOL),J(VOL),r(VOL),pu(VOL),M(VOL){
  for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int w=0;w<W;w++)for(int z=0;z<P;z++){
   int i=idx(x,y,w,z),h=0;
   for(int j:{1,4,5})for(int a:{j,-j}){
    adj[i][h++]=idx(x+a,y,w,z);
    adj[i][h++]=idx(x,y+a,w,z+a*q*x);
    adj[i][h++]=idx(x,y,w+a,z);
   }
   double chi=q&&y%5?(sqrt(5.)-1)/4:1.;
   psi[i]=polar(chi,delta*mod(q?2*(z-q*x*y):2*z+y,5));
   norm2+=norm(psi[i]);
  }
 }
 int idx(int x,int y,int w,int z){return ((mod(x,X)*Y+mod(y,Y))*W+mod(w,W))*P+mod(z,P);}
 void avg(const V&a,V&out){
  for(int i=0;i<VOL;i+=P){
   double t=0;for(int j=i;j<i+P;j++)t+=a[j];
   for(int j=i;j<i+P;j++)out[j]=t/P;
  }
 }
 void run(int a,int b,int d,int law,int offset,double g,double probe,int end){
  double eps=1./d,k=K0*eps*eps,H=1+K0-k,lam=k*(5-sqrt(5.))/2;
  double m00=1,m01=0,m10=0,m11=1;
  for(int n=0;n<4;n++){
   double c=2+.04*(slope(n)-lam);
   double x=c*m00-m10,y=c*m01-m11;
   m10=m00;m11=m01;m00=x;m01=y;
  }
  double angle=acos((m00+m11)/2);
  Z past=(polar(1.,angle)-m00)/m01;
  for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int w=0;w<W;w++)for(int z=0;z<P;z++){
   int i=idx(x,y,w,z);
   double ph=tau*offset*w/W;
   double ab=.1*((x%5==a&&y%5==0)*cos(delta*(z%5)+ph)+(y%5==b)*cos(delta*mod(z+w,5)+ph));
   u[i]=ab+probe*psi[i].real();p[i]=ab+probe*(psi[i]*past).real();
  }
  auto lap=[&](const V&f,int i){
   double l=0,h=0;
   for(int j=0;j<6;j++){l+=f[i]-f[adj[i][j]];h+=f[i]-f[adj[i][j+12]];}
   return k*l+H*h;
  };
  double peak=0;
  for(double x:p)peak=max(peak,eps*abs(x));
  for(int n=0;n<=end;n++){
   for(double x:u)peak=max(peak,eps*abs(x));
   if(peak>1)abort();
   if(n==1||n==2*d||n==4*d||n==8*d||n==16*d||n==32*d){
    double line[18]={double(n),peak,angle};
    for(int i=0;i<VOL;i++){
     int w=(i/P)%5;
     line[3+w]+=u[i]/(VOL/5);
     Z z=10.*u[i]*conj(psi[i])/norm2;
     line[8+w]+=z.real();line[13+w]+=z.imag();
    }
    fwrite(line,8,18,stdout);
   }
   if(n==end)break;
   avg(u,m);
   for(int i=0;i<VOL;i++){
    double l=lap(m,i)/C;s[i]=m[i]-l;v[i]=u[i]-l;bs[i]=s[i]/sqrt(1+s[i]*s[i]);
   }
   for(int i=0;i<VOL;i++){
    double s1=0,s2=0,t1=0,t2=0;
    for(int j=0;j<6;j++){
     int l=adj[i][j],h=adj[i][j+(law==0?12:6)];
     double x=v[i]-v[l],y=v[i]-v[h];
     s1+=x*x;s2+=y*y;t1+=(bs[i]+bs[l])*x;t2+=(bs[i]+bs[h])*y;
    }
    double density=law==0?k*s1+H*s2:(law==1?k*s1:k*((4*s1+s2)/5));
    J[i]=law==0?k*t1+H*t2:(law==1?k*t1:k*((4*t1+t2)/5));
    double h=sqrt(1+s[i]*s[i]);
    r[i]=g*(J[i]+density/(2*h*h*h))-eps*eps*eps*eps*s[i]*s[i]*s[i]*s[i]*s[i];
   }
   avg(J,pu);avg(r,M);
   double fp=slope(n);
   for(int i=0;i<VOL;i++)p[i]=2*u[i]-p[i]+.04*(fp*u[i]-lap(u,i)+M[i]-lap(M,i)/C+g*(J[i]-pu[i]));
   u.swap(p);
  }
 }
};
int main(){
 int big,n,q,size;
 while(scanf("%d%d%d%d",&big,&n,&q,&size)==4){
  Graph m(big,n,q);
  for(int i=0;i<size;i++){
   int a,b,d,law,offset,end;double g,probe;
   if(scanf("%d%d%d%d%d%lf%lf%d",&a,&b,&d,&law,&offset,&g,&probe,&end)!=8)return 1;
   m.run(a,b,d,law,offset,g,probe,end);
  }
 }
}
