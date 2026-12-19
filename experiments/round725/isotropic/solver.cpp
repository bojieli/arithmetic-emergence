#include<vector>
#include<cmath>
#include<algorithm>
using namespace std;
extern "C" int solve(int n,double* b,double* out,double tol){
 int N=n*n*n;
 vector<int> prev(3*N),next(3*N);
 for(int h=1,s=0;s<3;s++,h*=n)
 for(int i=0;i<N;i++){
    prev[s*N+i]=i-h+(i/h%n==0?n*h:0);
    next[s*N+i]=i+h-(i/h%n==n-1?n*h:0);
 }
 vector<double> u(N),r(N),p(N),A(N),g(9*N);
 double error=0;
 int worst=0;
 for(int axis=0;axis<3;axis++){
   double rr=0;
   for(int i=0;i<N;i++){
      u[i]=0;r[i]=p[i]=b[axis*N+i]-b[axis*N+prev[axis*N+i]];rr+=r[i]*r[i];
   }
   int j=0;
   for(;j<2000 && rr>N*tol*tol;j++){
     for(int s=0;s<3;s++){
       auto l=prev.data()+s*N,k=next.data()+s*N;auto c=b+s*N;
       for(int i=0;i<N;i++){
         double z=c[i]*(p[i]-p[k[i]])+c[l[i]]*(p[i]-p[l[i]]);
         A[i]=s?A[i]+z:z;
       }
     }
     double dot=0;
     for(int i=0;i<N;i++)dot+=A[i]*p[i];
     double a=rr/dot,nn=0;
     for(int i=0;i<N;i++){
       u[i]+=a*p[i];r[i]-=a*A[i];nn+=r[i]*r[i];
     }
     for(int i=0;i<N;i++)p[i]=r[i]+nn/rr*p[i];
     rr=nn;
   }
   if(j>=2000)return -1;
   worst=max(worst,j);
   for(int k=0;k<3*N;k++)g[axis*3*N+k]=u[next[k]]-u[k%N]+(k/N==axis);
   double div=0;
   for(int i=0;i<N;i++){
     double z=0;
     for(int s=0;s<3;s++){
       int k=s*N+i,t=s*N+prev[k];z+=b[k]*g[axis*3*N+k]-b[t]*g[axis*3*N+t];
     }
     div+=z*z;
   }
   error=max(error,sqrt(div/N));
 }
 out[9]=error;out[10]=0;
 for(int i=0;i<3;i++)for(int j=0;j<3;j++){
   double z=0,f=0;
   for(int k=0;k<3*N;k++)z+=b[k]*g[3*N*i+k]*g[3*N*j+k];
   for(int k=i*N;k<(i+1)*N;k++)f+=b[k]*g[3*N*j+k];
   out[3*i+j]=z/N;out[10]=max(out[10],abs(z-f)/N);
 }
 return worst;
}
