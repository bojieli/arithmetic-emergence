#include <complex>
#include <cmath>
#include <cstdio>
using namespace std;
using Z=complex<double>;
struct Mode {
  double L,D,T,R[4];Z p,x,y,tmp;
  void set(int idx,int n,int N,int law,Z initial=0.) {
    double h=acos(-1.)*idx/N;
    const double K0=.20890894205034952,K=K0/(n*n);
    L=12*(K*pow(sin(h),2)+(1+K0-K)*pow(sin(5*h),2));T=1-L/(12*(1+K0));D=law==1?12*K*(.8*pow(sin(h),2)+.2*pow(sin(4*h),2)):L;
    double f=.2*log(84.79318771573914)-.8;
    double a=1.,b=0.,c=0.,d=1.;
    for(int j=0;j<4;j++){
        R[j]=2+.04*((j==0||j==3?f:-f/(1+.04*f))-L);
        double u=R[j]*a-c,v=R[j]*b-d;
        c=a;d=b;a=u;b=v;
    }
    p=(exp(Z(0.,-acos((a+d)/2)))-a)/b;
    x=initial;y=initial*p;
  }
  void step(int j,Z v=0.){tmp=R[j]*x-y+.04*v;}
  void update(){y=x;x=tmp;}
  Z project(){return (y-conj(p)*x)/(p-conj(p));}
};
struct Wave{int idx,i,j; double a,b,c,d;};
int main(){
 int P,id,n,N,drop,law;double g;Wave w[2];int read[8];
 while(scanf("%d%d%d%d%lf%d",&P,&id,&n,&N,&g,&drop)==6){
  if(scanf("%d",&law)!=1)return 4;
  for(auto &a:w)if(scanf("%d%d%d%lf%lf%lf%lf",&a.idx,&a.i,&a.j,&a.a,&a.b,&a.c,&a.d)!=7)return 4;
  for(int &j:read)if(scanf("%d",&j)!=1)return 4;
  int q=w[0].idx,r=w[1].idx;
  Mode u[11];int idx[]={q,r,2*q,3*q,q+r,2*r,2*q+r,2*q+r,4*q,4*q,4*q};
  for(int j=0;j<11;j++)u[j].set(idx[j],n,N,law,j<2?Z(w[j].a,w[j].b):0.);
  int a[]={0,0,0,1,0,1,0,2};
  int b[]={0,2,1,1,4,2,3,2};
  double C[9];
  for(int j=0;j<8;j++){
      auto &x=u[a[j]],&y=u[b[j]],&z=u[j+2];
      double lam=law==2?1.:law==3?0.:-37./3.;
      double kernel=law<=1?x.D+y.D+z.D:1.5*lam*z.L-3*(1-lam)*(x.L+y.L-z.L);
      C[j]=(idx[j+2]==drop?0.:g)*x.T*y.T*z.T*kernel*(a[j]==b[j]?.5:1.);
  }
  C[8]=law<=1?-.5*g*u[10].T*pow(u[0].T,4)*(4*u[0].D-1.5*u[2].D-u[3].D+u[10].D):0.;
  for(int t=0;t<=4*P;t++){
     if(t%4==0&&(!(t&(t-1))||t%(4*P/32)==0)){
        printf("%d %d",id,t/4);
        for(int j=3;j<11;j++){Z v=u[j].project();printf(" %.17g %.17g",real(v),imag(v));}
        printf("\n");
     }
     int m=t%4;u[0].step(m);u[1].step(m);
     for(int j=0;j<8;j++)u[j+2].step(m,C[j]*u[a[j]].x*u[b[j]].x);
     Z v=u[0].x*u[0].x;
     u[10].step(m,C[8]*v*v);
     for(auto &a:u)a.update();
  }
 }
}
