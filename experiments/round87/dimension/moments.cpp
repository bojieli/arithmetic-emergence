#define MOMENT_RUN
#include "pulse.cpp"
#include <algorithm>
#include <fstream>
const int horizon=1128, after=1640, n=horizon+1;
Vec mu,goal;
// In-place solve J delta = residual, symmetric blocked by rows.
void solve(Vec &J,Vec &b){
 for(int k=0;k<n;k++){
  int imax=k;
  for(int i=k+1;i<n;i++)if(abs(J[i*n+k])>abs(J[imax*n+k]))imax=i;
  if(imax!=k){
   swap(b[k],b[imax]);for(int i=k;i<n;i++)swap(J[k*n+i],J[imax*n+i]);
  }
  auto p=&J[k*n];
  if(abs(p[k])<1e-26){cerr<<"indefinite "<<k<<" pivot "<<p[k]<<"\n";exit(1);}
  for(int j=k+1;j<n;j++){
   auto r=&J[n*j];
   double w=r[k]/p[k];
   b[j]-=w*b[k];
   for(int i=k+1;i<n;i++)r[i]-=w*p[i];
  }
 }
 for(int k=n-1;k>=0;k--){
  for(int i=k+1;i<n;i++)b[k]-=J[k*n+i]*b[i];
  b[k]/=J[k*n+k];
 }
}
Vec product(const Vec &v,const Vec &a,int nout){
 Vec d(nout);
 for(int i=0;i<nout;i++){
  double acc=0;
  for(int j=0;j<n;j++)acc+=a[j]*(v[i+j]+v[abs(i-j)])*.5;
  d[i]=acc;
 }
 return d;
}
Vec response(const Vec &q){
 Vec p=q,v=q,r{1};
 for(int i=0;i<int(v.size())-1;i++){
  double c=2+h*h*(.2*log(u[i%4])-.8-7.5),d=h*h*7.5*.5;
  for(int j=0;j<int(v.size())-1-i;j++)p[j]=c*v[j]+d*(v[abs(j-1)]+v[j+1])-p[j];
  v.swap(p);r.push_back(v[0]);
 }
 return r;
}
double maxdif(const Vec &r,const Vec &s,int i,int j){
 double e=0;for(int k=i;k<=j;k++)e=max(e,abs(r[k]-s[k]));return e;
}
int main(){
 cout<<setprecision(17);
 L=after+2*horizon;
 auto x=axis(false,false);
 mu=join(x,x,.5);
 L=after;goal=join(mu,x,2./3.);
 Vec a(n);a[0]=1.;
 for(int t=0;t<22;t++){
  auto d=product(mu,a,2*n-1),fit=product(d,a,n);
  double e=maxdif(fit,goal,0,horizon);
  cout<<"iter "<<t<<" "<<e<<endl;
  if(e<5e-15)break;
  Vec J(n*n);
  for(int i=0;i<n;i++){
   fit[i]-=goal[i];
   for(int j=0;j<n;j++)J[n*i+j]=d[i+j]+d[abs(i-j)];
  }
  solve(J,fit);
  for(int i=0;i<n;i++)a[i]-=fit[i];
 }
 auto f=product(product(mu,a,after+n),a,after+1),r=response(f),s=response(goal);
 cout<<"moments "<<maxdif(f,goal,0,horizon)<<" "<<maxdif(f,goal,horizon+1,after)<<endl;
 cout<<"temporal "<<maxdif(r,s,0,horizon)<<" "<<maxdif(r,s,horizon+1,after)<<endl;
 cout<<"coefficient";
 for(double x:a)cout<<" "<<x;
 cout<<endl;
 for(int i=0;i<=after;i++)cout<<"row "<<i<<" "<<mu[i]<<" "<<goal[i]<<" "<<f[i]<<" "<<r[i]<<" "<<s[i]<<"\n";
 return 0;
}
