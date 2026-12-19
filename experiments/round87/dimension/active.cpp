#include <algorithm>
#define ACTIVE_RUN
#include "pulse.cpp"
#include <numeric>
Vec factor(int m){
 Vec p{1};
 for(int i=0;i<12;i++){
   Vec t(p.size()+m-1,0);
   for(int j=0;j<int(p.size());j++)for(int k=0;k<m;k++)t[k+j]+=p[j]/m;
   p=t;
 }
 int d=6*(m-1);
 Vec beta(d+1);
 p.push_back(0);p.push_back(0);
 for(int j=0;j<=d;j++)beta[j]=p[d+j]-p[d+j+2];
 return beta;
}
void trial(const Vec &mu,int m){
 Vec b=factor(m),v(L+1),w(L+1),g(L+1),k(L+1),responses;
 double peak=*max_element(b.begin(),b.end()),l2=sqrt(inner_product(b.begin(),b.end(),b.begin(),0.));
 int n=4*int(b.size());
 for(int t=0;t<n;t++){
  double C=2+h*h*(.2*log(u[t%4])-.8-7.5),D=h*h*7.5*.5;
  double source=t%4==0?h*h*b[b.size()-1-t/4]/peak:0.;
  for(int j=0;j<n-t;j++){
    w[j]=C*v[j]+D*(v[abs(j-1)]+v[j+1])-w[j]+mu[j]*source;
    k[j]=C*g[j]+D*(g[abs(j-1)]+g[j+1])-k[j]+mu[j]*(t==0?h*h:0.);
  }
  v.swap(w);g.swap(k);
  if(t%4==3)responses.push_back(g[0]);
 }
 double reference=inner_product(b.begin(),b.end(),responses.begin(),0.)/peak;
 cout<<" "<<peak<<" "<<l2<<" "<<v[0]<<" "<<reference;
}
#ifndef MIXED_RUN
int main(){
 cout<<setprecision(17);
 auto base=axis(false,false),diff=axis(true,false),shortaxis=axis(false,true);
 string id; int d,mode;
 while(cin>>id>>d>>mode){
   vector<double> weights(d);
   for(auto &v:weights)cin>>v;
   Vec f=mode==2?diff:base;
   double sum=weights[0];
   for(int i=1;i<d;i++){
     double s=sum+weights[i];
     f=join(f,(i==d-1&&mode==1)?shortaxis:base,sum/s);
     sum=s;
   }
   cout<<id;
   for(int m:{24,48})trial(f,m);
   cout<<endl;
 }
}
#endif
