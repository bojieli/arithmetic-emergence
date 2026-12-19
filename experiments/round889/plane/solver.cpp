#include<vector>
#include<cmath>
#include<algorithm>
using namespace std;
extern "C" int solve(int n,double* b,double* out,double tol){
 int N=n*n;
 vector<double>u(N),p(N),r(N),w(N),q(N),A(N),g(4*N),sol(2*N);
 auto prev=[&](int i,int h){return i-h+(i/h%n==0?n*h:0);};
 auto next=[&](int i,int h){return i+h-(i/h%n==n-1?n*h:0);};
 auto apply=[&](double *x,double *y){
   for(int s=0,h=1;s<2;s++,h*=n){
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
 for(int s=0,h=1;s<2;s++,h*=n){
    auto a=b+s*N;
    for(int i=0;i<N;i++)w[i]+=a[i]+a[prev(i,h)];
 }
 for(int i=0;i<N;i++)w[i]=1/w[i];
 int worst=0;
 for(int ax=0;ax<2;ax++){
  double rr=0;
  int h=ax?n:1;
  auto a=b+ax*N;
  for(int i=0;i<N;i++){
    u[i]=0;r[i]=a[i]-a[prev(i,h)];
    p[i]=r[i]*w[i];rr+=p[i]*r[i];
  }
  int j=0;
  for(;j<2000 && rr>N*tol*tol/9;j++){
   apply(p.data(),A.data());
   double dot=0;
   for(int i=0;i<N;i++)dot+=A[i]*p[i];
   double step=rr/dot,nn=0;
   for(int i=0;i<N;i++){
     u[i]+=step*p[i];r[i]-=step*A[i];nn+=w[i]*r[i]*r[i];
   }
   for(int i=0;i<N;i++)p[i]=w[i]*r[i]+nn/rr*p[i];
   rr=nn;
  }
  worst=max(j,worst);
  apply(u.data(),A.data());
  double error=0,mean=0;
  for(int i=0;i<N;i++){
   double z=a[i]-a[prev(i,h)]-A[i];
   error+=z*z;mean+=u[i];
  }
  mean/=N;
  for(int i=0;i<N;i++)sol[ax*N+i]=u[i]-mean;
  for(int k=0;k<2*N;k++)g[ax*2*N+k]=u[next(k%N,k<N?1:n)]-u[k%N]+(k/N==ax);
  out[9+ax]=sqrt(error/N);
 }
 for(int i=0;i<2;i++)for(int j=i;j<2;j++){
    double cov=0,val=0,flux=0;
    for(int k=0;k<N;k++)cov+=sol[i*N+k]*sol[j*N+k];
    for(int k=0;k<2*N;k++)val+=b[k]*g[2*N*i+k]*g[2*N*j+k];
    for(int k=i*N;k<(i+1)*N;k++)flux+=b[k]*g[2*N*j+k];
    out[i+j]=val/N;
    out[3+i+j]=cov/N;
    out[6+i+j]=abs(flux-val)/N;
 }
 double isolated=0,parallel=0,trans=0;
 for(int axis=0;axis<2;axis++)for(int j=0;j<n;j++){
    int off=axis?N+j:j*n,h=axis?n:1;
    double c=0;
    for(int i=off;i<off+n*h;i+=h)c+=1/b[i];
    c=n/c;isolated+=c*n;
    for(int i=off;i<off+n*h;i+=h){
        double x=g[axis*2*N+i]-c/b[i],y=g[(1-axis)*2*N+i];
        parallel+=b[i]*x*x;trans+=b[i]*y*y;
    }
 }
 out[11]=isolated/(2*N);out[12]=parallel/(2*N);out[13]=trans/(2*N);
 return worst;
}
