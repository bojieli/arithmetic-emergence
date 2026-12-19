#include <cmath>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
constexpr int n=265,nf=305,p=16,num=33;
double grid[num][p][325];
struct basis{
 double x[p][nf],q[p][n],R[p][p];
 void init(int k,int t,double a){
  int j=clamp(k-1,0,num-4);
  double w[4];
  for(int b=0;b<4;b++){
   w[b]=1;for(int c=0;c<4;c++)if(c!=b)w[b]*=(k+a-j-c)/(b-c);
  }
  for(int i=0;i<p;i++){
   for(int l=0;l<nf;l++){
    double v=0;for(int b=0;b<4;b++)v+=w[b]*grid[j+b][i][l+5*t];
    x[i][l]=v;
    if(l<n)q[i][l]=v;
   }
   for(int b=0;b<i;b++){
    double v=0;for(int l=0;l<n;l++)v+=q[i][l]*q[b][l];
    R[b][i]=v;
    for(int l=0;l<n;l++)q[i][l]-=v*q[b][l];
   }
   double v=0;for(double y:q[i])v+=y*y;
   if(v<1e-24){R[i][i]=1;for(double &y:q[i])y=0;continue;}R[i][i]=sqrt(v);for(double &y:q[i])y/=R[i][i];
  }
 }
 double fit(double *y,bool emit=false){
  double z[n],h[p]={};copy(y,y+n,z);
  for(int i=0;i<p;i++){
   for(int l=0;l<n;l++)h[i]+=z[l]*q[i][l];
   for(int l=0;l<n;l++)z[l]-=h[i]*q[i][l];
  }
  double norm=0;for(double x:z)norm+=x*x;
  if(emit){
   for(int i=p-1;i>=0;i--){
    for(int j=i+1;j<p;j++)h[i]-=R[i][j]*h[j];
    h[i]/=R[i][i];
   }
   cout<<norm;
   for(double x:h)cout<<" "<<x;
   for(int l=n;l<nf;l++){
    double v=0;for(int j=0;j<p;j++)v+=x[j][l]*h[j];
    cout<<" "<<v;
   }
   cout<<'\n';
  }
  return norm;
 }
};
basis bank[5][num],tmp;
int main(){
 for(auto &m:grid)for(auto &row:m)for(auto &x:row)cin>>x;
 for(int t=0;t<5;t++)for(int k=1;k<num-1;k++)bank[t][k].init(k,t,0);
 double y[n];cout<<setprecision(17);
 while(cin>>y[0]){
  for(int l=1;l<n;l++)cin>>y[l];
  for(int t=0;t<5;t++){
  double best=1e100;int T=-1,K=-1;
  for(int k=1;k<num-1;k++){
   double v=bank[t][k].fit(y);
   if(v<best){best=v;T=t;K=k;}
  }
  double a=0;
  for(double step:{.4,.08,.012,.001}){
   double v[3];
   for(int j=-1;j<=1;j++){tmp.init(K,T,a+j*step);v[j+1]=tmp.fit(y);}
   double den=v[0]+v[2]-2*v[1];
   if(den>0)a=clamp(a+.5*step*(v[0]-v[2])/den,-.99,.99);
  }
  cout<<T<<" "<<(K-16+a)*.01<<" ";
  tmp.init(K,T,a);tmp.fit(y,true);
  }
 }
}
