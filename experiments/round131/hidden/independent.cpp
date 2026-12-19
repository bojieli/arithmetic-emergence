#include <cmath>
#include <complex>
#include <cstdio>
#include <vector>
using namespace std;
using Z=complex<double>;
using V=vector<double>;
using C=vector<Z>;
const double k=.20890894205034952,pi=acos(-1.),t=2*pi/5,gm=.001;
const double e=2./(2+.04*(.2*log(84.79318771573914)-.8)),f=2-e;
const double E=.5*(e*e+f*f),D=E*pow(.5/e+.5/f,2),J=D*k,c2=D*(1+k);
struct Edge {int i,j; Z rot; bool external;};
int id(int j,int x,int y,int w){return j*125+(x%5)*25+(y%5)*5+w%5;}
int main(){
 int L,b,s;
 while(scanf("%d%d%d",&L,&b,&s)==3){
  int n=125*L;
  double dx=2*pi/L;
  V m(n),p(n),B(n),db(n),a(n),G(n),M(n);
  C F(n),Q(n),A(n);
  vector<Edge> bonds;
  for(int j=0;j<L;j++)for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++){
   int i=id(j,x,y,w);
   m[i]=.05*cos(t*(w+s)+(L>1?j*dx:0.));
   F[i]=.1*(double(x==2&&y==0)+(y==b?polar(1.,w*t):Z()));
   bonds.push_back({i,id(j,x+1,y,w),1,false});
   bonds.push_back({i,id(j,x,y+1,w),polar(1.,x*t),false});
   bonds.push_back({i,id(j,x,y,w+1),1,false});
   if(L>1)bonds.push_back({i,id((j+1)%L,x,y,w),1,true});
  }
  auto kick=[&](double h){
   for(int i=0;i<n;i++){
    double u=m[i],x=1+e*e*u*u,y=1+f*f*u*u;
    B[i]=.5*u/E*(e*e*e/sqrt(x)+f*f*f/sqrt(y));
    db[i]=.5/E*(e*e*e/(x*sqrt(x))+f*f*f/(y*sqrt(y)));
    a[i]=G[i]=M[i]=0;A[i]=0;
   }
   for(auto &ed:bonds){
    int i=ed.i,j=ed.j;double dm=m[i]-m[j];
    Z df=F[i]-ed.rot*F[j];
    double r=dm*dm+.5*norm(df);
    double w=ed.external?c2/(dx*dx):J*(1-gm*(B[i]+B[j]));
    a[i]-=w*dm;a[j]+=w*dm;
    A[i]-=w*df;A[j]+=w*conj(ed.rot)*df;
    if(ed.external){G[i]+=.25*w*r;G[j]+=.25*w*r;}
    else{
     a[i]+=.5*J*gm*db[i]*r;a[j]+=.5*J*gm*db[j]*r;
     M[i]+=.25*J*(1-2*gm*B[i])*r;
     M[j]+=.25*J*(1-2*gm*B[j])*r;
    }
   }
   for(int i=0;i<n;i++){p[i]+=h*a[i];Q[i]+=h*A[i];}
  };
  auto verlet=[&](double h){
   kick(.5*h);
   for(int i=0;i<n;i++){m[i]+=h*p[i];F[i]+=h*Q[i];}
   kick(.5*h);
  };
  double h=.8/96,w=1/(2-cbrt(2.));
  for(int i=0;i<96;i++){verlet(w*h);verlet((1-2*w)*h);verlet(w*h);}
  for(int j=0;j<L;j++){
   long double K=0,U=0,H=0;
   for(int i=j*125;i<(j+1)*125;i++){
    K+=.5*(p[i]*p[i]+.5*norm(Q[i]));U+=M[i];H+=G[i];
   }
   printf("%.17g %.17g %.17g\n",double(K/125),double(H/125),double(U/125));
  }
 }
}
