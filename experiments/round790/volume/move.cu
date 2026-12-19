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
__global__
#endif
void detect(const double *a,const double*b,long n,int nz,int j,int width,int np,double dt,double*out){
#ifdef CPU
 for(int l=0;l<np;l++){
#else
 int l=blockIdx.x*blockDim.x+threadIdx.x;
 if(l>=np)return;
#endif
 long id=(l/width)*nz+j+l%width;
 double pos=0,vel=0;
 for(int m=0;m<25;m++){
   double re=0,im=0,vr=0,vi=0;
   for(int k=0;k<5;k++){
     long p=id+(5*m+k)*n;
     double u=a[p],v=dt>0?(u-b[p])/dt:b[p];
     double co=cos(2.5132741228718345*k),si=sin(2.5132741228718345*k);
     re+=u*co;im+=u*si;vr+=v*co;vi+=v*si;
   }
   pos+=re*re+im*im;vel+=vr*vr+vi*vi;
 }
 out[l]=pos/625;out[np+l]=vel/625;
#ifdef CPU
 }
#endif
}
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
 if(abs(stride*dt-1)>1e-9)return 5;
 double D=atof(argv[5]);
 int count=D>0?2:1;
 int half=lround(48/h),width=2*half+1;
 int rows=1+lround(48/dr),np=rows*width;
 if(rows>=nr)return 7;
 int out[4]={count,T,width,rows};fwrite(out,4,4,stdout);
 vector<double> y(2*np);
#ifndef CPU
 double *raw; CK(cudaMalloc(&raw,8*y.size()));
#endif
 for(int t=0;t<=T*stride;t++){
   if(t%stride==0)for(int g=0;g<count;g++){
      int j=nz/2+(2*g-1)*lround(D/(2*h))-half;
      if(j<0||j+width>nz)return 7;
#ifdef CPU
      detect(a,b,n,nz,j,width,np,t?dt:0,y.data());
#else
      detect<<<(np+127)/128,128>>>(a,b,n,nz,j,width,np,t?dt:0,raw);
      CK(cudaMemcpy(y.data(),raw,8*y.size(),cudaMemcpyDeviceToHost));
#endif
      if(fwrite(y.data(),8,y.size(),stdout)!=y.size())return 8;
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
