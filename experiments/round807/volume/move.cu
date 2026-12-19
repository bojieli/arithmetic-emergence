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
__global__ void detect(const double*a,const double*b,double*out,int nz,long n,int skip,int taps,double dt,bool initial){
 int k=blockIdx.x*blockDim.x+threadIdx.x;
 if(k>=taps)return;
 long j=blockIdx.y*nz+nz/2+(k-taps/2)*skip;
 double x=0,v=0,xx=0,vv=0;
 for(int q=0;q<125;q++,j+=n){
   double y=a[j],w=initial?b[j]:(y-b[j])/dt;
   x+=y;v+=w;xx+=y*y;vv+=w*w;
 }
 long l=2*(blockIdx.y*taps+k);
 out[l]=xx-x*x/125;out[l+1]=vv-v*v/125;
}
#endif
int main(int argc,char**argv){
 if(argc!=5)return 1;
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
 if(abs(stride*dt-1)>1e-9)return 5;
 // Axis line output initially downsampled to ~.5 spacing. 3D moments reported separately.
 int skip=max(1,int(lround(.5/h)));
 int ntap=2*(nz/2/skip)+1;
 int out[5]={nr,nz,T,skip,ntap};fwrite(out,4,5,stdout);
 vector<double> y(125L*nz),line(125L*ntap);
 vector<double> vol(2L*min(nr,36)*ntap);
 double*buf;CK(cudaMalloc(&buf,vol.size()*8));
 for(int t=0;t<=T*stride;t++){
   if(t%stride==0){
#ifdef CPU
      for(int q=0;q<125;q++)copy_n(a+q*n,nz,y.data()+q*nz);
#else
      CK(cudaMemcpy2D(y.data(),8*nz,a,n*8,8*nz,125,cudaMemcpyDeviceToHost));
#endif
      for(int q=0;q<125;q++)for(int j=0;j<ntap;j++)line[q*ntap+j]=y[q*nz+nz/2+(j-ntap/2)*skip];
      fwrite(line.data(),8,line.size(),stdout);
      detect<<<dim3((ntap+255)/256,min(nr,36)),256>>>(a,b,buf,nz,n,skip,ntap,dt,!t);
      CK(cudaMemcpy(vol.data(),buf,vol.size()*8,cudaMemcpyDeviceToHost));
      fwrite(vol.data(),8,vol.size(),stdout);
   }
   if(t==0||t==T*stride){
      // Integrated intensity at start and end, centered at measured centroid.
      vector<double> row(125L*nz);
      double weight=0,moment=0;
      auto power=[](const double*u,int j,int nz){
         double p=0;
         for(int q=0;q<125;q+=5){
            double re=0,im=0;
            for(int z=0;z<5;z++){
              double phase=2.5132741228718345*z;
              double v=u[(q+z)*nz+j];re+=v*cos(phase);im+=v*sin(phase);
            }
            p+=re*re+im*im;
         }
         return p/625;
      };
      for(int j=0;j<nz;j++){
         double p=power(y.data(),j,nz);weight+=p;moment+=p*(j-nz/2)*h;
      }
      double center=moment/weight;
      double total=0,ball=0,rms=0;
      for(int i=0;i<nr;i++){
#ifdef CPU
         for(int q=0;q<125;q++)copy_n(a+q*n+(long)i*nz,nz,row.data()+q*nz);
#else
         CK(cudaMemcpy2D(row.data(),8*nz,a+(long)i*nz,n*8,8*nz,125,cudaMemcpyDeviceToHost));
#endif
         for(int j=0;j<nz;j++){
           double u=power(row.data(),j,nz)*6.283185307179586*i*dr*dr*h;
           double z=(j-nz/2)*h-center;
           double r2=i*dr*i*dr+z*z;
           total+=u;rms+=u*r2;
           if(r2<=1600)ball+=u;
         }
      }
      fprintf(stderr,"moment %d %.12g %.12g %.12g %.12g\n",t/stride,center,total,ball,sqrt(rms/total));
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
