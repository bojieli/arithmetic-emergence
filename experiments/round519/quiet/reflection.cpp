#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
using namespace std;
int main(int argc,char**argv) {
 int T=atoi(argv[1]),L=atoi(argv[2]);
 double h=atof(argv[3]),dt=.1;
 int N=lround(L/h),M=lround(T/dt)+1;
 vector<double>F[2],x[2],v[2],g(N+1);
 for(int l=0;l<2;l++){
   F[l].resize(M);x[l].resize(N+1);v[l].resize(N+1);
   if(fread(F[l].data(),8,M,stdin)!=M)return 1;
 }
 for(int i=0;i<=N;i++)g[i]=exp(-dt*.25*pow(fmax(0.,(i*h-(L-200))/200),3));
 for(int n=0;n<M;n++){
    for(int l=0;l<2;l++){
       auto &y=x[l], &p=v[l], &z=F[l];
       auto direct=[&](int i,int n){
          int j=n-lround(i*h/dt);
          if(j<=1)return 0.;
          if(l==0)return z[j];
          return -(z[j]/(i*h)+(z[j+1]-z[j-1])/(2*dt));
       };
       y[N]=-direct(N,n);
       for(int i=1;i<N;i++){
          double a=y[i-1]+y[i+1]-(2.+l*(l+1.)/(i*i))*y[i];
          p[i]=g[i]*(p[i]+dt*a/(h*h));
          if(g[i]<1.)p[i]+=(g[i]-1)*(direct(i,n+1)-direct(i,n))/dt;
       }
       for(int i=1;i<N;i++)y[i]+=p[i]*dt;
       double q=y[1]/(l?h*h:h);
       fwrite(&q,8,1,stdout);
    }
 }
}
