
#include <cmath>
#include <cstdio>
#include <vector>
#include <complex>
using namespace std;
using z=complex<double>;
int main(){
  int p,m,a,b,c,cut,end,period;
  double A,x,y,v,l0,l1,l2,l3;
  while(scanf("%d%d%d%d%d%d%d%d%lf%lf%lf%lf%lf%lf%lf%lf",&p,&m,&a,&b,&c,&cut,&end,&period,&A,&x,&y,&v,&l0,&l1,&l2,&l3)==16){
    int n=4*p;
    double dt=1./m,k=p*p/144.,w=sqrt(1.3),link[]={l0,l1,l2,l3};
    vector<z> u(n),old(n),f(n),basis(p);
    for(int j=0;j<p;j++)basis[j]=polar(1.,2*acos(-1.)*j/p);
    auto coeff=[&](vector<z>&g,int i,int r){
      z s=0.;
      for(int j=0;j<p;j++)s+=g[i*p+j]*conj(basis[j*(r+p)%p]);
      return s/double(p);};
    for(int j=0;j<p;j++){
      z X=A*((a?polar(1.,x)*basis[j*a%p]:z(0))+(b?polar(1.,y)*basis[j*b%p]:z(0))),Z=c?A*polar(1.,v)*basis[j*c%p]:z(0);
      u[j]=1.+X;u[j+p]=1.-X;u[j+2*p]=1.+Z;u[j+3*p]=1.-Z;
    }
    for(int t=0;t<=end;t++){
      if(t%period==0){
        printf("%d",t);
        for(int r=0;r<p;r++){
          z val=.5*(coeff(u,2,r)-coeff(u,3,r));
          printf(" %.15g %.15g",val.real(),val.imag());
        }
        puts("");
      }
      for(int i=0;i<4;i++){
        int h=i<2?2:0;
        double q=link[i<2?2*i:i-2],r=link[i<2?2*i+1:i];
        for(int j=0;j<p;j++){
          int d=i*p+j;
          z s=u[d];
          f[d]=k*(u[d+(j==p-1?1-p:1)]+u[d+(j==0?p-1:-1)]-2.*s)
             +q*(u[h*p+j]-s)+r*(u[(h+1)*p+j]-s)
             -s*(1.3-.1*log(max(norm(s),1e-200)));
        }
      }
      if(cut)for(int i:{0,2})for(int r:{cut,-cut}){
          z g=.5*(coeff(f,i,r)+coeff(f,i+1,r));
          for(int j=0;j<p;j++)for(int h:{i,i+1})f[h*p+j]-=g*basis[j*(r+p)%p];
      }
      if(!t)for(int i=0;i<n;i++)old[i]=u[i]*z(1,-dt*w)+f[i]*(.5*dt*dt);
      for(int i=0;i<n;i++)old[i]=2.*u[i]-old[i]+dt*dt*f[i];
      old.swap(u);
    }
  }
}