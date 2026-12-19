// Legendre-Galerkin in polar angle, mass-lumped linear elements in log radius.
#include <algorithm>
#include <array>
#include <vector>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <cassert>
using namespace std;
const int cap=12;
using V=array<double,cap>;
struct M{V a[cap]{};V& operator[](int i){return a[i];}};
int n,d;
struct Q{double u,w; V v{},z{},x{};double c;};
vector<Q> gauss(int count){
 vector<Q> out;
 for(int i=0;i<count;i++){
    double u=cos(acos(-1.)*(i+.75)/(count+.5)),f=0,p=0;
    for(int j=0;j<10;j++){
        double a=1,b=u;
        for(int l=2;l<=count;l++){double c=((2*l-1)*u*b-(l-1)*a)/l;a=b;b=c;}
        p=count*(a-u*b)/(1-u*u);u-=b/p;
    }
    if(u<=0)continue;
    for(int j=0;j<7;j++){
      double phi=(j+.5)*acos(-1.)/14, a=u*u,b=1-a,c=cos(2*phi),m=cos(4*phi);
      Q t={u,2./(7*b*p*p)};
      t.v={1,(3*a-1)/2,b*c,(35*a*a-30*a+3)/8,(7*a-1)*b*c,b*b*m};
      V du={0,3*u,-2*u*c,(140*a-60)*u/8,(16-28*a)*u*c,-4*u*b*m};
      V dp={0,0,-2*b*sin(2*phi),0,-2*(7*a-1)*b*sin(2*phi),-4*b*b*sin(4*phi)};
      t.c=sqrt(b)*cos(phi);
      for(int k=0;k<d;k++){t.z[k]=b*du[k];t.x[k]=-u*t.c*du[k]-sin(phi)/sqrt(b)*dp[k];}
      out.push_back(t);
    }
 }
 for(int k=0;k<d;k++){
    double n=0;for(auto &q:out)n+=q.w*q.v[k]*q.v[k];
    for(auto &q:out){q.v[k]/=sqrt(n);q.z[k]/=sqrt(n);q.x[k]/=sqrt(n);}
 }
 return out;
}
const int ell[]={0,2,2,4,4,4};
struct Row{M K,U,R;V x{},dx{},dm{};double r,w;};
void solve(double beta,double dx,double delta,double h,int angular){
 d=angular;n=2*d;assert(n<=cap);
 int N=round(16/h)+1;
 double R=6*sqrt(acos(-1.)/2),mu=-4.5/(R*R);
 auto quad=gauss(14);
 vector<Row> a(N);
 for(int i=0;i<N;i++){
    auto &t=a[i];
    double r=t.r=R*exp(-9+i*h);
    t.w=r*r*r*h*((i==0||i+1==N)?.5:1.);
    t.x[0]=2/pow(acos(-1.),.25)*exp(-.5*pow(r/R,2))/pow(R,1.5);
    t.x[d]=erf(r/R)/r;
    for(int k=0;k<d;k++){
        double ang=t.w*ell[k]*(ell[k]+1)/(r*r);
        t.K[k][k]+=ang;t.K[k+d][k+d]+=.5*(ang+(i==N-1?r*(ell[k]+1):0));
    }
 }
 for(int i=0;i<N-1;i++){
    double fac=sqrt(a[i].r*a[i+1].r)/h;
    for(int k=0;k<n;k++){
        double w=fac*(k<d?1:.5);
        a[i].K[k][k]+=w;a[i+1].K[k][k]+=w;a[i].U[k][k]-=w;
    }
    for(auto &q:quad)for(int k=0;k<d;k++)for(int j=0;j<d;j++){
      for(int ax=0;ax<2;ax++){
        double u=ax?q.c:q.u;
        auto &grad=ax?q.x:q.z;
        double lk=-u*q.v[k]+.5*h*grad[k],lj=-u*q.v[j]+.5*h*grad[j];
        double rk=u*q.v[k]+.5*h*grad[k],rj=u*q.v[j]+.5*h*grad[j];
        double w=fac*q.w*(ax?dx:delta);
        a[i].K[k][j]+=w*lk*lj;a[i+1].K[k][j]+=w*rk*rj;a[i].U[k][j]+=w*lk*rj;
      }
    }
 }
 int it=0;double err=0;
 for(;it<60;it++){
    for(int i=0;i<N;i++){
        Row &p=a[i];
        M D=p.K;
        p.R=p.U;p.dx={};p.dm={};
        for(int j=0;j<n;j++)for(int k=0;k<n;k++){
            p.dx[j]-=D[j][k]*p.x[k];
            if(i)p.dx[j]-=a[i-1].U[k][j]*a[i-1].x[k];
            if(i+1<N)p.dx[j]-=p.U[j][k]*a[i+1].x[k];
        }
        for(auto &q:quad){
            double x=0,y=0;
            for(int j=0;j<d;j++){x+=p.x[j]*q.v[j];y+=p.x[j+d]*q.v[j];}
            double z=beta*y*y*y*y;
            for(int j=0;j<d;j++){
                double w=p.w*q.w*q.v[j];
                p.dx[j]+=w*x*(y+mu);
                p.dx[j+d]+=.5*w*(x*x-z*y);
                p.dm[j]+=w*x;
                for(int k=0;k<d;k++){
                    double w2=w*q.v[k];
                    D[j][k]-=w2*(y+mu);D[j][k+d]-=w2*x;
                    D[j+d][k]-=w2*x;D[j+d][k+d]+=2.5*w2*z;
                }
            }
        }
        if(i)for(int j=0;j<n;j++)for(int k=0;k<n;k++){
            auto &q=a[i-1];double e=q.U[k][j];
            p.dx[j]-=e*q.dx[k];p.dm[j]-=e*q.dm[k];
            for(int l=0;l<n;l++)D[j][l]-=e*q.R[k][l];
        }
        for(int j=0;j<n;j++){
            int pivot=j;for(int k=j+1;k<n;k++)if(abs(D[k][j])>abs(D[pivot][j]))pivot=k;
            swap(D[j],D[pivot]);swap(p.R[j],p.R[pivot]);
            swap(p.dx[j],p.dx[pivot]);swap(p.dm[j],p.dm[pivot]);
            double z=1./D[j][j];
            p.dx[j]*=z;p.dm[j]*=z;
            for(int k=0;k<n;k++){p.R[j][k]*=z;D[j][k]*=z;}
            for(int k=0;k<n;k++)if(k!=j){
                double b=D[k][j];
                p.dx[k]-=b*p.dx[j];p.dm[k]-=b*p.dm[j];
                for(int l=0;l<n;l++){D[k][l]-=b*D[j][l];p.R[k][l]-=b*p.R[j][l];}
            }
        }
    }
    double norm=0,dx=0,dm=0;
    for(int i=N-1;i>=0;i--){
        auto &p=a[i];
        if(i+1<N)for(int j=0;j<n;j++)for(int k=0;k<n;k++){
            p.dx[j]-=p.R[j][k]*a[i+1].dx[k];p.dm[j]-=p.R[j][k]*a[i+1].dm[k];
        }
        for(int j=0;j<d;j++){double w=p.w*p.x[j];norm+=w*p.x[j];dx+=w*p.dx[j];dm+=w*p.dm[j];}
    }
    double shift=(.5*(1-norm)-dx)/dm,ea=0,eb=0;
    for(auto &p:a)for(int j=0;j<n;j++){
        p.dx[j]+=shift*p.dm[j];
        if(j<d)ea+=p.dx[j]*p.dx[j]*p.w;
        else eb=max(eb,abs(p.dx[j]/p.x[d]));
    }
    err=max({sqrt(ea),eb,abs(shift/mu)});
    if(err<1.e-9)break;
    double t=min(1.,.35/err);mu+=t*shift;
    for(auto &p:a)for(int j=0;j<n;j++)p.x[j]+=t*p.dx[j];
 }
 double mass=0,rxy=0,rz=0,peak=0,part=0;
 for(auto &p:a)for(auto &q:quad){
    double x=0,y=0;for(int j=0;j<d;j++){x+=q.v[j]*p.x[j];y+=q.v[j]*p.x[j+d];}
    double w=p.w*q.w*x*x;mass+=w;rz+=w*p.r*p.r*q.u*q.u;rxy+=w*p.r*p.r*(1-q.u*q.u)*.5;
    peak=max(peak,y);part+=p.w*q.w*pow(x-p.x[0],2);
 }
 cout<<mu<<" "<<mass<<" "<<sqrt(rxy)<<" "<<sqrt(rz)<<" "<<peak<<" "<<part<<" "<<it<<" "<<err<<"\n";
}
int main(){
 double beta,dx,delta,h;int k;cout<<setprecision(15);
 while(cin>>beta>>dx>>delta>>h>>k)solve(beta,dx,delta,h,k);
}
