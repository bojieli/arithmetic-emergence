#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int N=125;
template<class T>void get(T *p,int n){if(fread(p,sizeof(T),n,stdin)!=(size_t)n)exit(2);}
int main(){
 int cfg[3];get(cfg,3);
 int n=cfg[0],rate=cfg[1],B=cfg[2],size=n*N;
 double dt=1./rate,h=80./n;
 vector<double> K(N*N),v(N),k(N),input(n),x(size),y(size),p(size),g(size);
 get(K.data(),N*N);get(v.data(),N);get(k.data(),N);
 for(auto &u:k)u/=12*h*h;
 for(int b=0;b<B;b++){
   get(input.data(),n);
   fill(x.begin(),x.end(),0.);
   // field layout [label,space], contiguous spatial derivatives
   for(int j=0;j<N;j++)for(int i=0;i<n;i++)y[j*n+i]=input[i]*v[j];
   for(int s=0;s<=36*rate;s++){
     if(s%(rate/2)==0&&s>=8*rate){
       double avg=0;
       for(int j=0;j<N;j++)avg+=x[j*n+n/2];
       avg/=N;
       fwrite(&avg,8,1,stdout);
     }
     if(s==36*rate)break;
     for(int i=0;i<size;i++)p[i]=x[i]*(2+x[i]);
     cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,N,n,N,.5,K.data(),N,p.data(),n,0.,g.data(),n);
     for(int j=0;j<N;j++){
       const double *a=x.data()+j*n,*f=g.data()+j*n;
       double *c=y.data()+j*n;
       double coef=k[j];
       for(int i=2;i<n-2;i++){
         double lap=16*(a[i+1]+a[i-1])-30*a[i]-a[i-2]-a[i+2];
         c[i]=2*a[i]-c[i]+dt*dt*(coef*lap-(1+a[i])*f[i]);
       }
       for(int i:{0,1,n-2,n-1}){
         double lap=16*(a[(i+1)%n]+a[(i+n-1)%n])-30*a[i]-a[(i+n-2)%n]-a[(i+2)%n];
         c[i]=2*a[i]-c[i]+dt*dt*(coef*lap-(1+a[i])*f[i]);
       }
     }
     if(!s)for(auto &a:y)a*=-dt;
     x.swap(y);
   }
 }
}
