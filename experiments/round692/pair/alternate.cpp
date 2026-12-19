#include <cmath>
#include <cstdio>
#include <algorithm>
#include <cstdlib>
using namespace std;
constexpr int n=800;
using row=double[808];
using grid=row[7];
grid X,Y,B;
row inv,f,jump;
double g[5];
int main(int argc,char**argv){
 double dt=atof(argv[1]),end=atof(argv[2]),m=.17274575140626314,b=atof(argv[3]);
 for(int i=0;i<5;i++)g[i]=.4*(m*cos(4*M_PI*i/5)+b*cos(2*M_PI*i/5));
 auto x=X,y=Y;
 for(auto q:{x,y})for(int c=0;c<7;c++)if(fread(q[c],8,n+1,stdin)!=n+1)return 1;
 for(int k=1;k<=n;k++){inv[k]=1./k;double d=.25*dt*pow(max(0.,(k-400)/400.),3);f[k]=(1-d)/(1+d);jump[k]=dt*dt/(1+d);}
 for(int t=0;t<=round(end/dt);t++){
  if(t%int(round(2/dt))==0){
   double out[14];int i=0;
   for(int k:{5,160,161}){
    for(int j:{1,2}){
     double a=0,bv=0;for(int z=0;z<5;z++){a+=cos(2*M_PI*j*z/5)*x[z][k];bv+=sin(2*M_PI*j*z/5)*x[z][k];}
     out[i++]=a/5;out[i++]=bv/5;
    }
   }
   for(int k:{160,161}){double v=0;for(int a=0;a<5;a++)v+=.4*x[a][k];out[i++]=(v+2*x[5][k]+x[6][k])/5;}fwrite(out,8,i,stdout);
  }
  for(int c=0;c<7;c++){
   auto u=x[c];u[n+1]=u[n];u[n+2]=u[n-1];
   for(int k=1;k<=n;k++)B[c][k]=u[k]*(2+inv[k]*u[k]);
  }
  row mean;
  for(int k=1;k<=n;k++)mean[k]=.2*(B[0][k]+B[1][k]+B[2][k]+B[3][k]+B[4][k]);
  for(int c=0;c<7;c++){
   auto u=x[c],v=y[c],q=B[c];
   row G;
   if(c<5){
    auto a=B[(c+1)%5],b1=B[(c+4)%5],d=B[(c+2)%5],e=B[(c+3)%5];
    for(int k=1;k<=n;k++)G[k]=g[0]*q[k]+g[1]*(a[k]+b1[k])+g[2]*(d[k]+e[k])+.125*(mean[k]-B[5][k]);
   }else if(c==5)for(int k=1;k<=n;k++)G[k]=.125*(2*q[k]-B[6][k]-mean[k]);
   else for(int k=1;k<=n;k++)G[k]=.25*(q[k]-B[5][k]);
   for(int k=1;k<=n;k++){
    double lap=((k==1?u[k]:-u[k-2])+16*(u[k-1]+u[k+1])-30*u[k]-u[k+2])/12;
    double a=lap-.5*(1+u[k]*inv[k])*G[k];
    v[k]=t?u[k]+f[k]*(u[k]-v[k])+jump[k]*a:u[k]+dt*(v[k]+.5*dt*a);
   }
  }
  swap(x,y);
 }
}
