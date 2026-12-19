#define main square_main
#include "moments.cpp"
#undef main
constexpr int k=1301, ext=2304;
Vec multiply(const Vec &v,const Vec &a,int nout){
 Vec d(nout);
 for(int i=0;i<nout;i++){
  double acc=0;
  for(int j=0;j<k;j++)acc+=a[j]*(v[i+j]+v[abs(i-j)])*.5;
  d[i]=acc;
 }
 return d;
}
int main(){
 cout<<setprecision(17);
 L=ext+2*(k-1);
 auto x=axis(false,false);
 mu=join(x,x,.5);
 L=ext;goal=join(mu,x,2./3.);
 Vec a(k);a[0]=1.;
 for(int t=0;t<22;t++){
  auto d=multiply(mu,a,n+k-1),fit=multiply(d,a,n);
  double e=maxdif(fit,goal,0,horizon);
  cout<<"iter "<<t<<" "<<e<<endl;
  if(e<5e-15)break;
  Vec J(n*k),G(n*n);
  for(int i=0;i<n;i++){
   fit[i]-=goal[i];
   for(int j=0;j<k;j++)J[k*i+j]=d[i+j]+d[abs(i-j)];
   for(int j=0;j<=i;j++){
    double v=0;
    for(int l=0;l<k;l++)v+=J[k*i+l]*J[k*j+l];
    G[n*i+j]=G[n*j+i]=v;
   }
  }
  solve(G,fit);
  for(int i=0;i<n;i++)for(int j=0;j<k;j++)a[j]-=J[k*i+j]*fit[i];
 }
 auto f=multiply(multiply(mu,a,ext+k),a,ext+1),r=response(f),s=response(goal);
 cout<<"moments "<<maxdif(f,goal,0,horizon)<<" "<<maxdif(f,goal,horizon+1,ext)<<endl;
 cout<<"temporal "<<maxdif(r,s,0,horizon)<<" "<<maxdif(r,s,horizon+1,ext)<<endl;
 cout<<"coefficient";
 for(double x:a)cout<<" "<<x;
 cout<<endl;
 for(int i=0;i<=ext;i++)cout<<"row "<<i<<" "<<mu[i]<<" "<<goal[i]<<" "<<f[i]<<" "<<r[i]<<" "<<s[i]<<"\n";
}
