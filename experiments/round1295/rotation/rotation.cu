#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include "graph.h"
#include "tables.h"
using namespace std;
constexpr double B=.95;
#define CK(call) do{auto e=(call);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__constant__ double V[45],D[45];
__global__ void drift(double*x,const double*p,int n,int w,double dt){
 int j=blockIdx.x*blockDim.x+threadIdx.x;
 if(j>=w&&j<n*w)x[j]+=p[j]*dt;
}
__global__ void synth(const double*x,double*q,int n,int m,int Q,double h){
 int a=blockIdx.x*blockDim.x+threadIdx.x,i=a/(25*Q),j=a%25,k=a/25%Q;
 if(i==0||i>=n)return;
 double y=0;
 for(int l=0;l<m;l++)y+=V[k*m+l]*x[25*(i*m+l)+j];
 q[a]=y*(2+y/(i*h));
}
__global__ void kick(const double*x,double*p,const double*q,int n,int m,int Q,double h,double dt){
 int a=blockIdx.x*blockDim.x+threadIdx.x,i=a/(25*m),j=a%25,l=a/25%m,w=25*m;
 if(i==0||i>=n)return;
 double r=i*h,F=0;
 for(int k=0;k<Q;k++){
  int u=25*(i*Q+k);double y=0;
  for(int v=0;v<m;v++)y+=V[k*m+v]*x[25*(i*m+v)+j];
  F+=D[k*m+l]*(1+y/r)*(q[u+nx[j]]+q[u+px[j]]+q[u+ny[j]]+q[u+py[j]]-4*q[u+j]);
 }
 double lap=(x[a-w]+x[a+w]-2*x[a])/(h*h)-2*l*(2*l+1)*x[a]/(r*r);
 p[a]+=dt*(B*lap+F/16);
}
int main(int argc,char**argv){
 int L=atoi(argv[1]),m=L/2+1,Q=L+1,w=m*25,mode=atoi(argv[5]);
 double h=atof(argv[2]),dt=atof(argv[3]),e=atof(argv[4]),A=.0512,W=20;
 int n=ceil((sqrt(B)*4800+108)/h),size=(n+1)*w;
 const double *v=L==4?V4:L==6?V6:V8,*d=L==4?D4:L==6?D6:D8,*weights=L==4?W4:L==6?W6:W8;
 CK(cudaMemcpyToSymbol(V,v,m*Q*sizeof(double)));CK(cudaMemcpyToSymbol(D,d,m*Q*sizeof(double)));
 vector<double>x(size),p(size);
 for(int i=1;i<=n;i++){
  double r=i*h,F=A*exp(-.5*r*r/(W*W)),phi=-.5*(m0*m0+m1*m1)*A*A*sqrt(M_PI)*W*W*W*erf(r/W)/(4*B*r);
  double g=e*r*F*r*r/(sqrt(5.)*W*W),a=mode==3?0:g,b=mode==2?0:mode==1?-g:g;
  for(int j=0;j<25;j++){
   int t=i*w+j;
   x[t]=r*(phi+F*(r0[j]+r1[j]));p[t]=r*F*(m0*i0[j]+m1*i1[j]);
   x[t+25]=a*r0[j]+b*r1[j];p[t+25]=a*m0*i0[j]+b*m1*i1[j];
  }
 }
 double *u,*z,*q;size_t bytes=size*sizeof(double);
 CK(cudaMalloc(&u,bytes));CK(cudaMalloc(&z,bytes));CK(cudaMalloc(&q,(n+1)*25*Q*sizeof(double)));
 CK(cudaMemcpy(u,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(z,p.data(),bytes,cudaMemcpyHostToDevice));
 int grid=(size+127)/128,gq=((n+1)*25*Q+127)/128;
 double k=1/(2-cbrt(2.)),l=1-2*k;
 for(int t=0;t<=lround(4800/dt);t++){
  if(t%lround(.5/dt)==0){
   double row[12]={};bool all=t%lround(12/dt)==0;
   CK(cudaMemcpy(x.data(),u,all?bytes:2*w*sizeof(double),cudaMemcpyDeviceToHost));
   CK(cudaMemcpy(p.data(),z,2*w*sizeof(double),cudaMemcpyDeviceToHost));
   for(int j=0;j<25;j++){
    double rate=p[w+j]/(25*h);
    row[8]+=rate*r0[j];row[9]+=rate*i0[j];row[10]+=rate*r1[j];row[11]+=rate*i1[j];
    double g=x[w+j]/(25*h);
    row[0]+=g*r0[j];row[1]+=g*i0[j];row[2]+=g*r1[j];row[3]+=g*i1[j];
   }
   if(all){
    CK(cudaMemcpy(p.data(),z,bytes,cudaMemcpyDeviceToHost));
    for(int i=1;i<n;i++){
     double r=i*h,K=0,H=0,J=0,I=0,U=0;
     for(int a=0;a<m;a++){
      double P=0,G=0,X=0,kin=0,grad=0,ang=2*a*(2*a+1)/(r*r);
      for(int j=0;j<25;j++){
       int b=i*w+a*25+j;double slope=(x[b+w]*i-x[b]*(i+1))/sqrt(i*(i+1.))/h;
       P+=p[b];X+=x[b];G+=slope;kin+=.5*(p[b]*p[b]+B*ang*x[b]*x[b]);grad+=.5*B*slope*slope;
      }
      K+=kin;H+=kin-(P*P+B*ang*X*X)/50;J+=grad;I+=grad-B*G*G/50;
     }
     for(int b=0;b<Q;b++){
      double y[25]={};
      for(int j=0;j<25;j++){
       for(int a=0;a<m;a++)y[j]+=v[b*m+a]*x[i*w+a*25+j];
       y[j]*=2+y[j]/r;
      }
      for(int j=0;j<25;j++){
       int X=j/5,Z=j%5;
       double dx=y[5*((X+1)%5)+Z]-y[j],dy=y[5*X+(Z+X)%5]-y[j];
       U+=weights[b]*(dx*dx+dy*dy)/64;
      }
     }
     double f=clamp((24-r)/h+.5,0.,1.);
     row[4]+=K+J+U;row[5]+=H+I+U;row[6]+=f*(H+U)+(r<24?I:0);row[7]+=f*(K+U)+(r<24?J:0);
    }
    for(int j=4;j<8;j++)row[j]*=h/25;
   }
   if(fwrite(row,sizeof(double),12,stdout)!=12)return 2;
  }
  if(t==lround(4800/dt))break;
  drift<<<grid,128>>>(u,z,n,w,k*.5*dt);
  for(int a=0;a<3;a++){
   synth<<<gq,128>>>(u,q,n,m,Q,h);
   kick<<<grid,128>>>(u,z,q,n,m,Q,h,dt*(a==1?l:k));
   drift<<<grid,128>>>(u,z,n,w,(a==2?k:k+l)*.5*dt);
  }
 }
 CK(cudaDeviceSynchronize());
}
