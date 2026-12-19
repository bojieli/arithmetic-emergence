#ifndef CPU
#include <cuda_runtime.h>
#else
#define __constant__
#define __global__
struct D {int x,y;};
D blockIdx,blockDim,threadIdx;
#endif
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
#define CHECK(x) do{auto e=(x);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ int idx[125*5];
__constant__ double wt[5];
__global__ void step(const double *a,double *b,int n,double h,double dt,bool first,int onset){
 int r=blockIdx.x*blockDim.x+threadIdx.x,c=blockIdx.y;
 if(r>=n||!r)return;
 int i=c*n+r;double v=a[i],R=r*h,inv=1/R;
 double m=r==1?-a[i]:a[i-2],p=r+2<n?a[i+2]:a[c*n+2*n-r-3];
 double lap=(16*(a[i-1]+(r+1<n?a[i+1]:v))-m-p-30*v)/(12*h*h);
 double g=0;
 for(int k=0;k<5;k++){double x=a[idx[c*5+k]*n+r];g+=wt[k]*x*(2+x*inv);}
 double acc=lap-.5*(1+v*inv)*g;
 double d=fmax(0.,(R-onset)/400),f=.25*dt*d*d*d;
 b[i]=first?v+dt*(b[i]+.5*dt*acc):(2*v-(1-f)*b[i]+dt*dt*acc)/(1+f);
}
#include "monitor.h"
__global__ void shell_detector(const double *a,const double *b,int n,Shell *s,int onset){
 int c=threadIdx.x;if(c>=125)return;
 int q=blockIdx.x,r=q==0?150:q==1?400:q==2?1200:onset,i=c*n+r;
 double u=a[i],g=0;
 for(int k=0;k<5;k++){double x=a[idx[c*5+k]*n+r];g+=wt[k]*x*(2+x/r);}
 double lap=(16*(a[i-1]+a[i+1])-a[i-2]-a[i+2]-30*u)/12;
 s[q].v[c]=(u-b[i])/dt0+.5*dt0*(lap-.5*(1+u/r)*g);
 s[q].g[c]=(8*(a[i+1]-a[i-1])+a[i-2]-a[i+2])/12-u/r;
 s[q].u[c]=u;
}
int main(int argc,char**argv){
 if(argc!=3)return 4;
 int onset=atoi(argv[1]),T=atoi(argv[2]),n=onset+401,N=125*n;
 if((onset!=2400&&onset!=3200)||T%500||T<=0)return 5;
 int ids[625];double w[5];vector<double> x(N),y(N);
 if(fread(ids,4,625,stdin)!=625||fread(w,8,5,stdin)!=5||fread(x.data(),8,N,stdin)!=N||fread(y.data(),8,N,stdin)!=N)return 2;
 for(int j=0;j<Mode;j++){
    if(fread(mass+j,8,1,stdin)!=1||fread(&basis[j*Width],sizeof(Z),Width*125,stdin)!=Width*125)return 2;
 }
 if(getchar()!=EOF)return 2;
 int S=4;
 vector<Shell> host(Batch*S);
 vector<Frame> buf[4];
#ifdef CPU
 copy(ids,ids+625,idx);copy(w,w+5,wt);
 vector<double> xx=x,yy=y;
 double *a=xx.data(),*b=yy.data();
 Shell *raw=host.data();
#else
 CHECK(cudaMemcpyToSymbol(idx,ids,sizeof(ids)));CHECK(cudaMemcpyToSymbol(wt,w,sizeof(w)));
 double *a,*b;CHECK(cudaMalloc(&a,8*N));CHECK(cudaMalloc(&b,8*N));
 CHECK(cudaMemcpy(a,x.data(),8*N,cudaMemcpyHostToDevice));CHECK(cudaMemcpy(b,y.data(),8*N,cudaMemcpyHostToDevice));
 Shell *raw;CHECK(cudaMalloc(&raw,host.size()*sizeof(Shell)));
#endif
 for(int t=0;t<=20*T;t++){
   if(t&&t%40==0){
      Shell *p=raw+((t/40-1)%Batch)*S;
#ifdef CPU
      for(blockIdx.x=0;blockIdx.x<S;blockIdx.x++)for(threadIdx.x=0;threadIdx.x<125;threadIdx.x++)shell_detector(a,b,n,p,onset);
#else
      shell_detector<<<S,128>>>(a,b,n,p,onset);
#endif
   }
   if(t%10000==0){
#ifdef CPU
     copy(a,a+N,x.begin());copy(b,b+N,y.begin());
#else
     CHECK(cudaMemcpy(x.data(),a,8*N,cudaMemcpyDeviceToHost));CHECK(cudaMemcpy(y.data(),b,8*N,cudaMemcpyDeviceToHost));
     if(t)CHECK(cudaMemcpy(host.data(),raw,host.size()*sizeof(Shell),cudaMemcpyDeviceToHost));
#endif
     double E=0,Ek=0,V=0;
     printf("E %d",t/20);
     for(int r=1;r<=onset;r++){
       for(int c=0;c<125;c++){
          int i=c*n+r;double u=x[i],g=0;
          for(int k=0;k<5;k++){double z=x[ids[5*c+k]*n+r];g+=w[k]*z*(2+z/r);}
          double lap=(16*(x[i-1]+x[i+1])-(r==1?-u:x[i-2])-x[i+2]-30*u)/12;
          double p=t?(u-y[i])/dt0+.5*dt0*(lap-.5*(1+u/r)*g):y[i];
          double dr=(8*(x[i+1]-x[i-1])+(r==1?-u:x[i-2])-x[i+2])/12-u/r;
          double pot=u*(2+u/r)*g/8;
          E+=scale*(.5*(p*p+dr*dr)+pot);
          if(r<=150){Ek+=scale*p*p*.5;V+=scale*pot;}
       }
       if(r==100||r==150||r==400||r==1200||r==onset)printf(" %.13g",E);
     }
     printf(" %.13g %.13g\n",Ek,V);fflush(stdout);
     if(!isfinite(E))return 3;
     if(t)for(int q=0;q<S;q++){
        for(int k=0;k<Batch;k++)buf[q].push_back(project(host[k*S+q]));
        int end=t/20;
        if(end==50000||end==T||(end>=150000&&(end-50000)%100000==0)){
          for(int taper=0;taper<2;taper++)analyze(buf[q],end,q==0?150:q==1?400:q==2?1200:onset,taper);
          buf[q].clear();
        }
     }
   }
   if(t==T*20)break;
#ifdef CPU
   blockDim.x=n;blockIdx.x=0;
   for(blockIdx.y=0;blockIdx.y<125;blockIdx.y++)for(threadIdx.x=1;threadIdx.x<n;threadIdx.x++)step(a,b,n,1.,dt0,!t,onset);
#else
   step<<<dim3((n+127)/128,125),128>>>(a,b,n,1.,dt0,!t,onset);
#endif
   swap(a,b);
 }
}
