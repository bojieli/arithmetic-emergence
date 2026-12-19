#include<vector>
#include<cmath>
#include<algorithm>
using namespace std;
extern "C" int solve(int n,double* b,double* out,double tol){
 int N=n*n*n;
 vector<double>u(N),p(N),r(N),w(N),q(N),A(N);
 auto prev=[&](int i,int h){return i-h+(i/h%n==0?n*h:0);};
 auto next=[&](int i,int h){return i+h-(i/h%n==n-1?n*h:0);};
 auto apply=[&](double *x,double *y){
   for(int s=0,h=1;s<3;s++,h*=n){
     auto a=b+s*N;
     int length=h*(n-1);
     for(int j=0;j<N;j+=h*n){
       for(int i=j;i<j+length;i++)q[i]=a[i]*(x[i]-x[i+h]);
       for(int i=j+length;i<j+h*n;i++)q[i]=a[i]*(x[i]-x[i-length]);
       for(int i=j;i<j+h;i++)y[i]=(s?y[i]:0)+q[i]-q[i+length];
       for(int i=j+h;i<j+h*n;i++)y[i]=(s?y[i]:0)+q[i]-q[i-h];
     }
   }
 };
 for(int s=0,h=1;s<3;s++,h*=n){
    auto a=b+s*N;
    for(int i=0;i<N;i++)w[i]+=a[i]+a[prev(i,h)];
 }
 double rr=0;
 for(int i=0;i<N;i++){
    r[i]=b[i]-b[prev(i,1)]; w[i]=1/w[i];
    p[i]=r[i]*w[i];rr+=p[i]*r[i];
 }
 int j=0;
 for(;j<2000 && rr>N*tol*tol/13;j++){
   apply(p.data(),A.data());
   double dot=0;
   for(int i=0;i<N;i++)dot+=A[i]*p[i];
   double a=rr/dot,nn=0;
   for(int i=0;i<N;i++){
     u[i]+=a*p[i];r[i]-=a*A[i];nn+=w[i]*r[i]*r[i];
   }
   for(int i=0;i<N;i++)p[i]=w[i]*r[i]+nn/rr*p[i];
   rr=nn;
 }
 apply(u.data(),A.data());
 double energy=0,error=0;
 for(int i=0;i<N;i++){
   double f=b[i]-b[prev(i,1)];
   energy+=b[i]+u[i]*(A[i]-2*f);
   error+=(f-A[i])*(f-A[i]);
 }
 out[0]=energy/N;out[1]=sqrt(error/N);
 return j;
}
