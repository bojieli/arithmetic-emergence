#include <cmath>
#include <array>
#include <cstdio>
#include <vector>
using namespace std;
constexpr double K=.20890894205034987,C=12*(1+K),D=25+K,pi=3.141592653589793;
void run(int N){
 const int n=N/2+1;
 vector<double> lambda(n),q(n),w(n),f(n);
 double m[4]={D/(N*N),D/1024,0,D/pow(N,4)};
 vector<array<double,8>> F(n);
 for(int i=0;i<n;i++){
  q[i]=2*pi*i/N;
  lambda[i]=4*(K*pow(sin(.5*q[i]),2)+pow(sin(2.5*q[i]),2));
  w[i]=(i==0||i==n-1?1.:2.)/N;
  f[i]=pow((1+2*cos(q[i])+2*cos(2*q[i]))/5,4);
 }
 for(int x=0;x<n;x++)for(int y=0;y<n;y++){
  const double L=lambda[x]+lambda[y],a=w[x]*w[y],b=f[x]*f[y];
  for(int z=0;z<=y;z++){
   double l=L+lambda[z],t=1-l/C,t2=t*t,wt=t2*a*w[z]*(z==y?1.:2.),f4=b*f[z];
   for(int j=0;j<4;j++){
    if(j==2&&l==0)continue;
    double u=wt/(l+m[j]*t2);
    F[x][j]+=u;F[x][4+j]+=u*f4;
   }
  }
 }
 for(int j=0;j<8;j++){
  for(int r=ceil(2*sqrt(N));r<=floor(4*sqrt(N));r++){
   double pot=0,force=0;
   for(int x=0;x<n;x++){
    pot+=F[x][j]*cos(q[x]*r);
    force+=F[x][j]*sin(q[x]*r)*sin(q[x]);
   }
   printf("%d %d %d %d %.12g %.12g %.12g %.12g\n",N,j/4,j%4,r,m[j%4]?1/(pow(N,3)*m[j%4]):0,pot,pot*4*pi*D*r,force*4*pi*D*r*r);
  }
 }
}
int main(){
 puts("N smooth law r mean potential potential_ratio force_ratio");
 for(int N:{160,320,640,1280})run(N);
}
