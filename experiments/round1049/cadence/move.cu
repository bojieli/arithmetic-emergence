#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
#ifdef CPU
#define CONST
#define KERNEL
#else
#include <cuda_runtime.h>
#define CONST __constant__
#define KERNEL __global__
#define CK(x) do{auto e=(x);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
#endif
CONST int idx[625];
constexpr double c2=.5080384924246152;
KERNEL void step(const double *a,double*b,const double*d,int nr,int nz,int L,double hr,double hz,double dt,bool first,bool lin){
#ifdef CPU
 for(int q=0;q<125;q++)for(int i=0;i<nr;i++)for(int j=0;j<nz;j++){
#else
 int q=blockIdx.y;
 int p=blockIdx.x*blockDim.x+threadIdx.x;
 if(p>=nr*nz)return;
 int i=p/nz,j=p%nz;
#endif
 long n=(long)nr*nz,offset=(long)i*nz+j,id=q*n+offset;
 if(i>=nr-2||!j||j==nz-1){
   b[id]=a[id];
#ifdef CPU
   continue;
#else
   return;
#endif
 }
 double x=a[id],f=4*x*(lin?2:2+x);
 for(int t=1;t<=4;t++){
    double v=a[idx[5*q+t]*n+offset];f-=v*(lin?2:2+v);
 }
 double grad=(lin?1:1+x)*f/16;
 const double*u=a+id;
 int v=(j+L-((nz/2)%L))%L;
 double zz=(d[q*L+v]*(u[1]-x)+d[q*L+(v?v-1:L-1)]*(u[-1]-x))*hz;
 double rr;
 if(!i)rr=2*(32*u[nz]-30*x-2*u[2*nz]);
 else{
   double m=u[i==1?0:-2*nz];
   rr=16*(u[-nz]+u[nz])-30*x-u[2*nz]-m+(8*(u[nz]-u[-nz])-u[2*nz]+m)/i;
 }
 double acc=zz+c2*hr*rr-grad;
 b[id]=first?x+dt*(b[id]+.5*dt*acc):2*x-b[id]+dt*dt*acc;
#ifdef CPU
 }
#endif
}
#ifndef CPU
__global__ void detect(const double*a,double*out,int nz,long n,int center,int taps,int skip){
 int k=blockIdx.x*blockDim.x+threadIdx.x;
 if(k>=taps)return;
 long j=blockIdx.y*nz+center+(k-taps/2)*skip;
 double power=0;
 for(int m=0;m<25;m++){
  double x=0,y=0;
  for(int q=0;q<5;q++,j+=n){
   x+=a[j]*cos(2.5132741228718345*q);
   y+=a[j]*sin(2.5132741228718345*q);
  }
  power+=x*x+y*y;
 }
 out[blockIdx.y*taps+k]=power/25;
}
#endif
int main(int argc,char**argv){
 if(argc!=6)return 1;
 double h=atof(argv[1]),dr=atof(argv[2]),dt=atof(argv[3]);int T=atoi(argv[4]);
 int hdr[4],ids[625];
 if(fread(hdr,4,4,stdin)!=4||fread(ids,4,625,stdin)!=625)return 2;
 int nr=hdr[0],nz=hdr[1],L=hdr[2],lin=hdr[3];
 long n=(long)nr*nz,N=125*n;
 vector<double> d0(L*125);
 if(fread(d0.data(),8,L*125,stdin)!=L*125)return 3;
 double *a,*b,*d;
#ifdef CPU
 vector<double> xa(N),xb(N);
 a=xa.data();b=xb.data();d=d0.data();copy(ids,ids+625,idx);
#else
 CK(cudaMemcpyToSymbol(idx,ids,sizeof(ids)));CK(cudaMalloc(&a,8*N));CK(cudaMalloc(&b,8*N));
 CK(cudaMalloc(&d,8*d0.size()));CK(cudaMemcpy(d,d0.data(),8*d0.size(),cudaMemcpyHostToDevice));
#endif
 vector<double> tmp(12L*5*nz);
 for(int q=0;q<125;q+=5)for(int i=0;i<nr;i+=12)for(auto field:{a,b}){
    int k=min(nr-i,12)*nz;
    if(fread(tmp.data(),8,k*5,stdin)!=k*5)return 4;
    double *ptr=field+q*n+(long)i*nz;
#ifdef CPU
    for(int m=0;m<5;m++)copy_n(tmp.data()+m*k,k,ptr+m*n);
#else
    CK(cudaMemcpy2D(ptr,n*8,tmp.data(),8*k,8*k,5,cudaMemcpyHostToDevice));
#endif
 }
 int stride=lround(1/dt);
 if(stride%5 || abs(stride*dt-1)>1e-9)return 5;
 double D=atof(argv[5]);
 int count=D>0?2:1;
 int half=lround(48/h),width=2*half+1;
 int out[3]={count,5*T,width};fwrite(out,4,3,stdout);
 vector<double> y(125L*width);
 const int taps=241,rows=25;
 if(nr<rows || fabs(h-.04)>1.e-10 || dr!=2.)return 9;
 vector<double> vol(taps*rows);
#ifndef CPU
 double*buf;CK(cudaMalloc(&buf,8*vol.size()));
#endif
 for(int t=0;t<=T*stride;t++){
   if(t%(stride/5)==0)for(int g=0;g<count;g++){
      int j=nz/2+(2*g-1)*lround(D/(2*h))-half;
      if(j<0||j+width>nz)return 7;
#ifdef CPU
      for(int q=0;q<125;q++)copy_n(a+q*n+j,width,y.data()+q*width);
#else
      CK(cudaMemcpy2D(y.data(),8*width,a+j,n*8,8*width,125,cudaMemcpyDeviceToHost));
#endif
      if(fwrite(y.data(),8,y.size(),stdout)!=y.size())return 8;
      if(g==0){
#ifdef CPU
       for(int l=0;l<rows;l++)for(int k=0;k<taps;k++){
        long i=l*nz+j+10*k;
        double power=0;
        for(int m=0;m<25;m++){
         double x=0,y=0;
         for(int q=0;q<5;q++,i+=n){
          x+=a[i]*cos(2.5132741228718345*q);
          y+=a[i]*sin(2.5132741228718345*q);
         }
         power+=x*x+y*y;
        }
        vol[l*taps+k]=power/25;
       }
#else
       detect<<<dim3(1,rows),256>>>(a,buf,nz,n,j+half,taps,10);
       CK(cudaMemcpy(vol.data(),buf,8*vol.size(),cudaMemcpyDeviceToHost));
#endif
       if(fwrite(vol.data(),8,vol.size(),stdout)!=vol.size())return 10;
      }
   }
   if(t==T*stride)break;
#ifdef CPU
   step(a,b,d,nr,nz,L,1/(12*dr*dr),1/(h*h),dt,!t,lin);
#else
   step<<<dim3((n+255)/256,125),256>>>(a,b,d,nr,nz,L,1/(12*dr*dr),1/(h*h),dt,!t,lin);
#endif
   swap(a,b);
 }
}
