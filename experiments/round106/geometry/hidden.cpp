#define MOMENT_RUN
#include "basis.hpp"
#include <array>
#include <algorithm>
const int limit=2800;
Vec solve(const Vec &mu,Vec rhs){
 int n=limit+1;
 vector<double>A(n*n);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i*n+j]=.5*(mu[i+j]+mu[abs(i-j)]);
 double p=1.;
 for(int i=0;i<n;i++){
  auto u=&A[n*i];if(u[i]<=0)abort();
  p=min(p,u[i]);
  for(int j=i+1;j<n;j++){
   auto y=&A[j*n];double t=y[i]/u[i];
   rhs[j]-=t*rhs[i];
   for(int k=i+1;k<n;k++)y[k]-=t*u[k];
  }
 }
 cerr<<"pivot "<<p<<"\n";
 for(int i=n-1;i>=0;i--){
  for(int j=i+1;j<n;j++)rhs[i]-=rhs[j]*A[n*i+j];
  rhs[i]/=A[n*i+i];
 }
 return rhs;
}
Vec realspace(Vec a,bool backward){
 Vec p(5*limit+6),q(p.size()),result(backward?limit+1:5*limit+1);q[0]=1;
 for(int n=0;n<=limit;n++){
  if(backward){
   double e=q[0]*a[0];for(int j=1;j<=5*n;j++)e+=2*q[j]*a[j];
   result[n]=e;
  }else for(int j=0;j<=5*n;j++)result[j]+=a[n]*q[j];
  if(n==limit)break;
  for(int j=0;j<=5*n+5;j++){
   double v=.2*(q[abs(j-1)]+q[j+1])+.8*(q[abs(j-5)]+q[j+5]);
   p[j]=(n?v:.5*v)-p[j];
  }
  p.swap(q);
 }
 return result;
}
void trace(const Vec &t,const Vec &f,const Vec &one){
 constexpr int N=400,J=N*N*5,S=36;
 vector<array<int,8>> links(J);
 for(int i=0;i<J;i++){
  int x=i/N/5,y=i/5%N,z=i%5,k=0;
  for(int s:{1,-1,5,-5}){
   links[i][k++]=((x+s+N)%N*N+y)*5+z;
   links[i][k++]=(x*N+(y+s+N)%N)*5+(z+x*s+5*N)%5;
  }
 }
 Vec old(J*S),now(J*S);now[0]=h*h;
 for(int n=1;n<=S;n++){
  for(int x:{0,5,10,20,40})for(int z=0;z<5;z++){
   auto p=&now[(x*N*5+z)*S];double a=0,b=0,c=0;
   for(int j=0;j<n;j++){a+=p[j]*t[j];b+=p[j]*f[j];c+=p[j]*one[j];}
   cout<<"sample "<<n<<" "<<x<<" "<<z<<" "<<a<<" "<<b<<" "<<c<<"\n";
  }
  if(n==S)break;
  double c=2+h*h*(.2*log(u[n%4])-.8-7.5);
  for(int x=-5*n;x<=5*n;x++){
   int dx=(abs(x)+4)/5;
   int ymax=5*(n-dx);
   for(int y=-ymax;y<=ymax;y++)for(int z=0;z<5;z++){
    int i=((x+N)%N*N+(y+N)%N)*5+z;
    int jmax=n-dx-(abs(y)+4)/5;
    auto p=&old[i*S],q=&now[i*S];
    double *a[8];for(int m=0;m<8;m++)a[m]=&now[links[i][m]*S];
    for(int j=0;j<=jmax;j++){
     double plane=.25*(a[0][j]+a[1][j]+a[2][j]+a[3][j])+a[4][j]+a[5][j]+a[6][j]+a[7][j];
     double axis=2.5*((j?q[j-1]:0.)+(j<S-1?q[j+1]:0.)+(j==1?q[0]:0.));
     p[j]=c*q[j]-p[j]+h*h*.75*(plane+axis);
    }
   }
  }
  old.swap(now);
 }
}
int main(){
 cout<<setprecision(17);
 L=2*limit;auto mu=axis(false,false);
 L=limit;auto target=join(mu,mu,.5);
 auto a=solve(mu,target),f=realspace(a,false),m=realspace(f,true);
 for(int i=0;i<=limit;i++){
  double v=0;for(int j=0;j<=limit;j++)v+=.5*a[j]*(mu[abs(i-j)]+mu[i+j]);
  cout<<"mom "<<i<<" "<<a[i]<<" "<<target[i]<<" "<<v<<" "<<m[i]<<"\n";
 }
 for(int i=0;i<=5*limit;i++)cout<<"source "<<i<<" "<<f[i]<<"\n";
 trace(target,m,mu);
}
