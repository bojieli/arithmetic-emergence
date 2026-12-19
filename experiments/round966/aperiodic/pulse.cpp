#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
constexpr int Q=125;
int main(int argc,char**argv){
 if(argc!=4)return 1;
 int n=atoi(argv[1]), nt=atoi(argv[2]);
 double h=6./n,d=2./nt/h,K=atof(argv[3]);if(K==0)K=h;
 int ids[Q][5];vector<double>a(n*Q);
 if(fread(ids,sizeof(ids),1,stdin)!=1 || fread(a.data(),8*n*Q,1,stdin)!=1)return 2;
 vector<double> X(n*Q),Y(n*Q);
 for(int i=0;i<n;i++){
  double r=(i-n/2)*h/.35;
  for(int q=0;q<Q;q++)X[i*Q+q]=abs(r)<1?pow(1-r*r,6):0;
 }
 for(int t=0;t<nt;t++){
  for(int i=0;i<n;i++){
   auto x=X.data()+i*Q,y=Y.data()+i*Q,l=X.data()+((i+n-1)%n)*Q,r=X.data()+((i+1)%n)*Q;
   double f[Q];
   for(int q=0;q<Q;q++)f[q]=x[q]*(2*K+h*x[q]);
   for(int q=0;q<Q;q++){
    auto m=ids[q];
    double g=(K+h*x[q])*(4*f[q]-f[m[1]]-f[m[2]]-f[m[3]]-f[m[4]])/16.;
    double z=d*d*(a[i*Q+q]*(r[q]-x[q])+a[((i+n-1)%n)*Q+q]*(l[q]-x[q])-g);
    y[q]=t?2*x[q]-y[q]+z:x[q]+.5*z;
   }
  }
  X.swap(Y);
 }
 return fwrite(X.data(),8,n*Q,stdout)==n*Q?0:3;
}
