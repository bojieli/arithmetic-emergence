#include <vector>
#include <algorithm>
using namespace std;
// Apply the continuous-time propagators without stepping the trajectory.
extern "C" void series(int n,int k,int q,const double *x0,const double *c,const double *v,const int* steps,const double* weights,const double* coeff,double top,double* out){
 vector<double> p0(n),p(x0,x0+n),work(n),next(n),d(n);
 const double sc=4/top;
 for(int i=0;i<n;++i)d[i]=v[i]*sc;
 for(int j=0;j<k;j++){
  for(int l=0;l<6;++l){
   double a=coeff[l*k+j];
   for(int i=0;i<n;++i)out[l*n+i]+=a*p[i];
  }
  if(j==k-1)break;
  for(int i=0;i<n;++i){work[i]=p[i]*c[i];next[i]=d[i]*work[i];}
  for(int l=0;l<q;++l){
   int s=steps[l];double a=-sc*weights[l];
   for(int i=0;i<n-s;++i)next[i]+=a*work[i+s];
   for(int i=s;i<n;++i)next[i]+=a*work[i-s];
  }
  for(int i=0;i<n;++i)next[i]=next[i]*c[i]-2*p[i]-p0[i];
  if(j==0)for(int i=0;i<n;++i)next[i]*=.5;
  swap(p,p0);swap(p,next);
 }
}
