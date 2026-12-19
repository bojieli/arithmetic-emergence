#include <random>
#include <cuda_runtime.h>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include "graph.h"
using namespace std;
#define CK(call) do{auto e=(call);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
constexpr double B=.95;
__global__ void drift(double*x,const double*p,int L,double d){
 int i=blockDim.x*blockIdx.x+threadIdx.x;
 if(i>=25&&i<L-25){i+=blockIdx.y*L;x[i]+=d*p[i];}
}
__global__ void kick(const double*x,double*p,int L,double h,double d,int ell,int full){
 int i=blockDim.x*blockIdx.x+threadIdx.x;if(i<25||i>=L-25)return;
 int j=i%25,k=i-j,b=blockIdx.y*L;
 double r=h*(i/25),u=x[i+b],X=1+x[i]/r;
 double acc=B*((x[i+b-25]+x[i+b+25]-2*u)/(h*h)-(b?ell*(ell+1)*u/(r*r):0.));
 double a=0,c=0;
 int js[]={j,nx[j],px[j],ny[j],py[j]};
 for(int t=0;t<5;t++){
  int m=k+js[t];double v=x[m],coef=t?1.:-4.;
  a+=coef*v*(2+v/r);
  c+=coef*x[m+b]*(full?1+v/r:1.);
 }
 if(!b)acc+=full?X*a/16:c/8;
 else acc+=full?u*a/(16*r)+X*c/8:c/8;
 p[i+b]+=d*acc;
}
int main(int argc,char**argv){
 double s=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]),W=16*s,A=.08/(s*s);
 int ell=atoi(argv[4]),full=atoi(argv[5]),T=lround(3072*s*s),n=ceil((sqrt(B)*T+86*s)/h),L=25*(n+1);
 vector<double>x(5*L),p(5*L);
 mt19937_64 rng(atoi(argv[6]));normal_distribution<double> normal;
 double dis[4][25],vel[4][25];
 for(int c=0;c<4;c++)for(int j=0;j<25;j++){dis[c][j]=normal(rng);vel[c][j]=.4*normal(rng);}
 for(int i=1;i<=n;i++){
  double r=i*h,F=A*exp(-.5*r*r/(W*W)),G=r*F*pow(r/W,ell);
  double phi=-.5*(m0*m0+m1*m1)*A*A*sqrt(M_PI)*W*W*W*erf(r/W)/(4*B*r);
  for(int j=0;j<25;j++){
   int z=i*25+j;
   x[z]=r*(phi+F*(r0[j]+r1[j]));p[z]=r*F*(m0*i0[j]+m1*i1[j]);
   if(i==n)continue;
   for(int c=0;c<4;c++){
    x[z+(c+1)*L]=G*dis[c][j];p[z+(c+1)*L]=G*vel[c][j];
   }
  }
 }
 double scaleP[5]={};
 for(int b=1;b<=4;b++){
  double P=0,D=0;
  for(int j=25;j<L-25;j++){
   double r=h*(j/25),tx=(x[j+25]-x[j-25])/(2*h)-x[j]/r,tp=(p[j+25]-p[j-25])/(2*h)-p[j]/r;
   double term=p[b*L+j]*tx-x[b*L+j]*tp;
   P+=term;scaleP[b]+=fabs(term);D+=tx*tx*exp(-.5*r*r/(W*W));
  }
  for(int j=25;j<L-25;j++){
   double r=h*(j/25),tx=(x[j+25]-x[j-25])/(2*h)-x[j]/r;
   p[b*L+j]-=(P/D)*tx*exp(-.5*r*r/(W*W));
  }
 }
 double *a,*v;size_t bytes=x.size()*sizeof(double);
 CK(cudaMalloc(&a,bytes));CK(cudaMalloc(&v,bytes));CK(cudaMemcpy(a,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(v,p.data(),bytes,cudaMemcpyHostToDevice));
 dim3 grid((L+127)/128,5);
 double f=1/(2-cbrt(2.)),g=1-2*f;
 for(int t=0;t<=lround(T/dt);t++){
  if(t%lround(12/dt)==0){
   CK(cudaMemcpy(x.data(),a,bytes,cudaMemcpyDeviceToHost));CK(cudaMemcpy(p.data(),v,bytes,cudaMemcpyDeviceToHost));
   double charge=0;
   for(int i=1;i<n;i++)for(int X=0;X<5;X++)for(int m=1;m<=2;m++){
    double ur=0,ui=0,pr=0,pi=0;
    for(int z=0;z<5;z++){
     int j=25*i+5*X+z;double c=cos(2*M_PI*m*z/5)/5,l=-sin(2*M_PI*m*z/5)/5;
     ur+=x[j]*c;ui+=x[j]*l;pr+=p[j]*c;pi+=p[j]*l;
    }
    charge+=m*(ui*pr-ur*pi);
   }
   printf("%.0f %.17g",t*dt,charge*h/5);
   int R=lround(24*s/h);
   vector<double> tx((R+1)*25),tp(tx.size());
   for(int j=25;j<(R+1)*25;j++){
    double r=(j/25)*h;
    tx[j]=(x[j+25]-x[j-25])/(2*h)-x[j]/r;
    tp[j]=(p[j+25]-p[j-25])/(2*h)-p[j]/r;
   }
   for(int b=1;b<=4;b++){
    double total=0,inner=0,cross=0,norm=0;
    for(int i=1;i<=n;i++)for(int X=0;X<5;X++)for(int z=0;z<5;z++){
     int k=b*L+i*25,j=k+5*X+z;double r=i*h;
     double dx=x[k+5*((X+1)%5)+z]-x[j],dy=x[k+5*X+(z+X)%5]-x[j],du=(x[j]-x[j-25])/h;
     double val=p[j]*p[j]+B*(du*du+ell*(ell+1)*x[j]*x[j]/(r*r))+(dx*dx+dy*dy)/8;
     total+=val;if(i<=R){
      inner+=val;
      int m=j-b*L;
      double gx=tx[25*i+5*((X+1)%5)+z]-tx[m],gy=tx[25*i+5*X+(z+X)%5]-tx[m],gu=(tx[m]-tx[m-25])/h;
      cross+=tp[m]*p[j]+B*(gu*du+2*tx[m]*x[j]/(r*r))+(gx*dx+gy*dy)/8;
      norm+=tp[m]*tp[m]+B*(gu*gu+2*tx[m]*tx[m]/(r*r))+(gx*gx+gy*gy)/8;
     }
    }
    double P=0;
    for(int j=25;j<L-25;j++){
     double r=h*(j/25),tx=(x[j+25]-x[j-25])/(2*h)-x[j]/r,tp=(p[j+25]-p[j-25])/(2*h)-p[j]/r;
     P+=p[b*L+j]*tx-x[b*L+j]*tp;
    }
    printf(" %.17g %.17g %.17g %.17g %.17g",total*h/25,inner*h/25,cross*h/25,norm*h/25,P/scaleP[b]);
   }
   puts("");
  }
  if(t==lround(T/dt))break;
  drift<<<grid,128>>>(a,v,L,.5*f*dt);
  kick<<<grid,128>>>(a,v,L,h,f*dt,ell,full);
  drift<<<grid,128>>>(a,v,L,.5*(f+g)*dt);
  kick<<<grid,128>>>(a,v,L,h,g*dt,ell,full);
  drift<<<grid,128>>>(a,v,L,.5*(f+g)*dt);
  kick<<<grid,128>>>(a,v,L,h,f*dt,ell,full);
  drift<<<grid,128>>>(a,v,L,.5*f*dt);
 }
}
