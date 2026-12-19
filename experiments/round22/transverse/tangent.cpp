#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
struct C{
 double x,y;
 C operator+(C b)const{return{x+b.x,y+b.y};}
 C operator-(C b)const{return{x-b.x,y-b.y};}
 C operator*(double a)const{return{x*a,y*a};}
 C operator*(C b)const{return{x*b.x-y*b.y,x*b.y+y*b.x};}
 double s()const{return x*x+y*y;}
 double dot(C z)const{return x*z.x+y*z.y;}
 C conj()const{return{x,-y};}
};
const int K=6;
struct U{C c[K];};
int main(int argc,char **argv){
 int n=atoi(argv[1]),m=atoi(argv[2])*n*n,L=atoi(argv[3]),mode=atoi(argv[4]);
 double eps=atof(argv[5]),v=.5,g=1/sqrt(1-v*v),alpha=.1;
 int R=n*L,p=12*n*n,N=(2*R+1)*p;
 double h=1./n,dt=1./m;
 vector<U> x(N),old(N),next(N);vector<C> a(p);
 int degree[K]={0,1,1,2,2,3};
 for(int j=0;j<p;j++)a[j]={cos(2*M_PI*j/p),sin(2*M_PI*j/p)};
 for(int r=0;r<2;r++){
  if(mode<2&&r!=mode)continue;
  double d=r==0?1.:-1.,u=d*v,w=sqrt(1+3*alpha+pow(2*n*n*sin(M_PI*r/p),2));
  for(int i=-R+1;i<R;i++){
   double z=i*h+d*12,phi=-g*w*u*z,A=exp(-.5*alpha*g*g*z*z);
   for(int j=0;j<p;j++){
    int l=(i+R)*p+j;
    C f=C{A*cos(phi),A*sin(phi)}*a[r*j],ft=f*C{alpha*g*g*u*z,g*w};
    for(int k=0;k<K;k++){
       double s=k==0||k==1||k==3?1:d;
       x[l].c[k]=x[l].c[k]+f*s;old[l].c[k]=old[l].c[k]+ft*s;
    }
   }
  }
 }
 for(int t=-1;t<=72*m;t++){
  for(int i=1;i<2*R;i++)for(int j=0;j<p;j++){
    int l=i*p+j,b=l+(j==0?p-1:-1),f=l+(j==p-1?1-p:1);
    C z=x[l].c[0];double S=z.s(),V=1.2-alpha*log(max(S,eps)),fac=S>eps?2*alpha/S:0;
    for(int k=0;k<K;k++){
      C u=x[l].c[k];
      C acc=(x[l-p].c[k]+x[l+p].c[k]-u*2)*(n*n)+(x[b].c[k]+x[f].c[k]-u*2)*(n*n*n*n)-u*(V+.2*degree[k]);
      if(k)acc=acc+z*(fac*z.dot(u));
      if(t<0)old[l].c[k]=u-old[l].c[k]*dt+acc*(dt*dt*.5);
      else next[l].c[k]=u*2-old[l].c[k]+acc*(dt*dt);
    }
  }
  if(t<0)continue;
  if(t%m==0){
    double H[K]={},D[K]={},E=0,Q=0,Y[2]={},I[2]={},phase[2]={},err=0,maxproj=0;
    for(int i=1;i<2*R;i++){
      C sig[2]={},eta[2]={};
      for(int j=0;j<p;j++){
        int l=i*p+j,b=l+(j==0?p-1:-1);
        for(int k=0;k<K;k++){
            C u=x[l].c[k],ut=(next[l].c[k]-old[l].c[k])*(.5/dt);
            H[k]+=u.s();D[k]+=ut.s();
            if(!k){
               E+=ut.s()+u.s()*(1.3-alpha*log(max(u.s(),eps)))+(u-x[l-p].c[k]).s()*n*n+(u-x[b].c[k]).s()*n*n*n*n;
               if(i==2*R-1)E+=u.s()*n*n;
               Q+=u.conj().operator*(ut).y;
            }
        }
        err+=(x[l].c[1]-x[l].c[0]).s();
        for(int r=0;r<2;r++){
           sig[r]=sig[r]+x[l].c[0]*a[r*j].conj();
           eta[r]=eta[r]+x[l].c[2]*a[r*j].conj();
        }
      }
      for(int r=0;r<2;r++){I[r]+=sig[r].s();Y[r]+=sig[r].dot(eta[r]);phase[r]+=(sig[r].conj()*eta[r]).y;}
    }
    double residual=H[2];
    for(int j=0;j<2;j++)if(I[j]>1.e-20*H[0])residual-=(Y[j]*Y[j]+phase[j]*phase[j])/(p*I[j]);
    printf("%d %.14g %.14g %.14g %.14g %.14g",t/m,E,Q,sqrt(err/H[0]),mode==1?0:Y[0]/I[0],mode==0?0:Y[1]/I[1]);
    printf(" %.14g",sqrt(max(0.,residual)/H[2]));
    for(int k=0;k<K;k++)printf(" %.14g %.14g",H[k],D[k]);
    printf("\n");
  }
  old.swap(x);x.swap(next);
 }
}
