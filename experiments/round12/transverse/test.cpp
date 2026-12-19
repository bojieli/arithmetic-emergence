#include <cmath>
#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdlib>
using namespace std;
struct C {
 double a,b;
 C operator+(C z)const{return {a+z.a,b+z.b};}
 C operator-(C z)const{return {a-z.a,b-z.b};}
 C operator*(double t)const{return {a*t,b*t};}
 double norm()const{return a*a+b*b;}
};
using V=vector<C>;
int main(int argc,char**argv){
 int N=atoi(argv[1]),m=atoi(argv[2]),sign=atoi(argv[3]),T=atoi(argv[4]),n=N+2,L=n*n*n,K=atoi(argv[7]);
 double off=atof(argv[8]),R=atof(argv[5]),eps=atof(argv[6]);
 V u(L),v(L),s(L),f(L);
 vector<double> en(L);
 int step[3]={1,n,n*n};
 auto d=[&](int i){return i-(N+1)*.5;};
 auto at=[&](int x,int y,int z){return x+n*(y+n*z);};
 vector<C> poly;
 for(int j=0;j<=K;j++)poly.push_back({R*cos(2*M_PI*j/K),R*sin(2*M_PI*j/K)});
 for(int iz=1;iz<=N;iz++)for(int iy=1;iy<=N;iy++)for(int ix=1;ix<=N;ix++){
   double x=d(ix),y=d(iy),z=d(iz)-off,r=sqrt(x*x+y*y),l=sqrt(r*r+z*z),theta=0;
   double D=hypot(r-R,z),amp=D/sqrt(1.8+D*D);
   auto norm=[&](C a){return sqrt((a.a-x)*(a.a-x)+(a.b-y)*(a.b-y)+z*z);};
   double la=norm(poly[0]);
   for(int j=0;j<K;j++){
     C a=poly[j],b=poly[j+1];double lb=norm(b);
     double det=-z*(a.a*b.b-a.b*b.a);
     double dd=l*la*lb+(l*l-x*a.a-y*a.b)*lb+(l*l-x*b.a-y*b.b)*la+((a.a-x)*(b.a-x)+(a.b-y)*(b.b-y)+z*z)*l;
     theta+=atan2(det,dd);la=lb;
   }
   theta=sign*theta+eps*sin(1.1*x+.7*y-.5*z)*exp(-D*D/8);
   u[at(ix,iy,iz)]={amp*cos(theta),amp*sin(theta)};
 }
 auto edges=[&](V& q){
  for(int i=1;i<=N;i++)for(int j=1;j<=N;j++){
    int b[]={at(1,i,j),at(i,1,j),at(i,j,1)};
    for(int k=0;k<3;k++){int p=b[k],t=step[k];q[p-t]=q[p];q[p+N*t]=q[p+(N-1)*t];}
  }
 };
 int P=atoi(argv[9]);double kick=atof(argv[10]);
 V a(P*L),b(P*L),c(P*L),rhs(P*L);
 for(int h=0;h<P;h++)for(int iz=1;iz<=N;iz++)for(int iy=1;iy<=N;iy++)for(int ix=1;ix<=N;ix++){
 int i=at(ix,iy,iz);double x=d(ix),y=d(iy),z=d(iz)-off;
 double t=kick*cos(2*M_PI*h/P)*sin(1.1*x+.7*y-.5*z)*exp(-(pow(hypot(x,y)-R,2)+z*z)/8);
 a[i+h*L]={u[i].a*cos(t)-u[i].b*sin(t),u[i].b*cos(t)+u[i].a*sin(t)};
 }
 double e0=0,g0=0;
 for(int it=0;it<=T*m;it++){
 if(it%m==0){
 double g=0,E=0;
 for(int iz=1;iz<=N;iz++)for(int iy=1;iy<=N;iy++)for(int ix=1;ix<=N;ix++){
 int i=at(ix,iy,iz);C avg={0,0};for(int h=0;h<P;h++) avg=avg+a[i+h*L]*(1./P);
 for(int h=0;h<P;h++){
 int j=i+h*L,y=i+n+((h+ix-N/2+P*N)%P)*L;
 g+=(a[j]-avg).norm();E+=.5*pow(a[j].norm()-1,2);
 if(ix<N)E+=(a[j]-a[j+1]).norm();if(iy<N)E+=(a[j]-a[y]).norm();if(iz<N)E+=(a[j]-a[j+n*n]).norm();
 }}
 if(!it){e0=E;g0=g;}
 printf("%d %d %d %.8g %d %.12g %.12g %.12g\n",N,m,P,kick,it/m,sqrt(g/g0),E/e0-1,g/P);}
 if(it==m*T)break;
 for(int st=0;st<4;st++){
 auto& w=st?b:a;double alpha=(st==0||st==3?1.:2.)/(6*m),beta=(st==2?1.:.5)/m;
 for(int h=0;h<P;h++)for(int iz=1;iz<=N;iz++)for(int iy=1;iy<=N;iy++)for(int ix=1;ix<=N;ix++){
 int i=at(ix,iy,iz),j=i+h*L,x=ix-N/2;
 int up=iy<N?i+n+((h+x+P*N)%P)*L:j,down=iy>1?i-n+((h-x+P*N)%P)*L:j;
 C z=w[j],t=z*(5+z.norm())-(w[j-(ix>1)]+w[j+(ix<N)]+w[up]+w[down]+w[j-(iz>1)*n*n]+w[j+(iz<N)*n*n]);
 rhs[j]={t.b,-t.a};c[j]=(st==0?a[j]:c[j])+rhs[j]*alpha;
 }
 if(st<3) for(int i=0;i<P*L;i++)b[i]=a[i]+rhs[i]*beta;
 }
 a.swap(c);
 }
}
