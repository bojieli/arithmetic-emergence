#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using V=std::vector<double>;
constexpr int n=128,m=25*n;
constexpr double h=2;
double T[5];bool linear;
void flip(const double*x,double*y){
 for(int i=0;i<25;i+=5)for(int j=0;j<5;j++){
 double sum=0;for(int k=0;k<5;k++)sum+=T[(j-k+5)%5]*x[i+k];
 y[i+j]=x[i+j]-.8*sum;}
}
void deriv(const double*x,double*f){
 double b[25]; for(int j=0;j<25;j++)b[j]=linear?(x[j]-1):x[j]*x[j];
 for(int q=0;q<5;q++)for(int z=0;z<5;z++){
 int j=q*5+z;
 f[j]=(linear?2:x[j])*(4*b[j]-b[(q+1)%5*5+z]-b[(q+4)%5*5+z]-b[5*q+(z+q)%5]-b[5*q+(z+5-q)%5])/16;
 }}
void acc(const V&x,V&a,bool rev){
 double sum=0;
 for(int i=0;i<n;i++){
 int j=25*i;
 double f[25],b[25],g[25],w[25];deriv(&x[j],f);
 if(rev){flip(&x[j],b);deriv(b,g);flip(g,w);for(int k=0;k<25;k++)f[k]=.5*(f[k]+w[k]);}
 for(int k=0;k<25;k++){
 int r=j+k;
 a[r]=(-x[(r+50)%m]-x[(r+m-50)%m]+16*(x[(r+25)%m]+x[(r+m-25)%m])-30*x[r])/(12*h*h)-f[k];
 sum+=a[r];}}
 for(double &z:a)z-=sum/m;
}
int main(int argc,char** argv){
 for(int i=0;i<5;i++)T[i]=cos(2*M_PI*i/5);
 double dt=atof(argv[1]); int stride=lround(5/dt);bool rev=atoi(argv[2])==1;linear=atoi(argv[2])==2;V x(m,1),p(m),a(m);
 if(fread(p.data(),8,m,stdin)!=m)return 1;
 acc(x,a,rev);
 auto run=[&](bool save){
 for(int i=0;i<=80*stride;i++){
 if(i==80*stride || (save && i%stride==0)){fwrite(x.data(),8,m,stdout);fwrite(p.data(),8,m,stdout);}
 if(i==80*stride)break;
 for(int j=0;j<m;j++){p[j]+=.5*dt*a[j];x[j]+=dt*p[j];}
 acc(x,a,rev);
 for(int j=0;j<m;j++)p[j]+=.5*dt*a[j];}};
 run(true);
 for(double &v:p)v=-v;
 V endx=x,endp=p,enda=a;
 run(false);
 x=endx;p=endp;a=enda;
 for(int i=0;i<m;i+=5){double s=0;for(int k=0;k<5;k++)s+=p[i+k];for(int k=0;k<5;k++)p[i+k]-=.4*s;}
 fwrite(x.data(),8,m,stdout);fwrite(p.data(),8,m,stdout);
 run(false);
}
