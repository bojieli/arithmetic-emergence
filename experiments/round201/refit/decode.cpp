#include <cmath>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
constexpr int n=265,nf=305,p=16,num=33;
double grid[num][p][325];
struct basis{
 double x[p][nf],q[p][n],R[p][p];
 void init(int t,double a1,double a2){
  for(int i=0;i<p;i++){
  double param=i<8?a1:a2;int k=lround(param);double a=param-k;
  int j=clamp(k-1,0,num-4);
  double w[4];
  for(int b=0;b<4;b++){
   w[b]=1;for(int c=0;c<4;c++)if(c!=b)w[b]*=(k+a-j-c)/(b-c);
  }
  {
   for(int l=0;l<nf;l++){
    double v=0;for(int b=0;b<4;b++)v+=w[b]*grid[j+b][i][l+5*t];
    x[i][l]=v;
    if(l<n)q[i][l]=v;
   }
   }
   for(int b=0;b<i;b++){
    double v=0;for(int l=0;l<n;l++)v+=q[i][l]*q[b][l];
    R[b][i]=v;
    for(int l=0;l<n;l++)q[i][l]-=v*q[b][l];
   }
   double v=0;for(double y:q[i])v+=y*y;
   R[i][i]=sqrt(v);for(double &y:q[i])y/=R[i][i];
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
basis bank[5][9][9],tmp;
int main(){
 for(auto &m:grid)for(auto &row:m)for(auto &x:row)cin>>x;
 for(int t=0;t<5;t++)for(int i=0;i<9;i++)for(int j=0;j<9;j++)bank[t][i][j].init(t,4+i*3,4+j*3);
 double y[n];cout<<setprecision(17);
 while(cin>>y[0]){
  for(int l=1;l<n;l++)cin>>y[l];
  for(int t=0;t<5;t++){
  double best=1e100;int T=-1;double a[2]={0,0};
  for(int i=0;i<9;i++)for(int j=0;j<9;j++){
   double v=bank[t][i][j].fit(y);
   if(v<best){best=v;T=t;a[0]=4+i*3;a[1]=4+j*3;}
  }
  for(double step:{1.,.6,.25,.08,.02,.005,.001,.0003}){
   for(int k=0;k<2;k++){
    double v[3],base=a[k];
    for(int j=-1;j<=1;j++){a[k]=base+j*step;tmp.init(T,a[0],a[1]);v[j+1]=tmp.fit(y);}
    double den=v[0]+v[2]-2*v[1];
    a[k]=clamp(base+(den>0?clamp(.5*step*(v[0]-v[2])/den,-2.,2.):0),2.,30.);
   }
  }
  cout<<T<<" "<<(a[0]-16)*.01<<" "<<(a[1]-16)*.01<<" ";
  tmp.init(T,a[0],a[1]);tmp.fit(y,true);
  }
 }
}
