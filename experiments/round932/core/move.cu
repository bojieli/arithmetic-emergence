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
KERNEL void step(const double *a,double*b,const double*d,int nr,int nz,int L,double hr,double hz,double dt,bool first,bool lin,const double* src,double radius,double h,double dr,double D){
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
 if(src && i*dr<fabs(radius)+8 && fabs((j-nz/2)*h-D/2)<fabs(radius)+8){
   double r=hypot(i*dr,(j-nz/2)*h-D/2);
   double w=fmin(1.,fmax(0.,(fabs(radius)+8-r)/16));
   w=w*w*w*(10+w*(-15+6*w));
   double y=src[id],z=x-y,fy=4*y*(2+y),fz=4*z*(2+z);
   for(int t=1;t<=4;t++){
     long ix=idx[5*q+t]*n+offset;
     double u1=src[ix],u2=a[ix]-u1;
     fy-=u1*(2+u1);fz-=u2*(2+u2);
   }
   long mirror=(long)i*nz+2*(nz/2+lround(D/(2*h)))-j;
   double X=a[q*n+mirror],Y=src[q*n+mirror],Z=X-Y;
   double Fx=4*X*(2+X),Fy=4*Y*(2+Y),Fz=4*Z*(2+Z);
   for(int t=1;t<=4;t++){
     long ix=idx[5*q+t]*n+mirror;
     double r1=a[ix],r2=src[ix],r3=r1-r2;
     Fx-=r1*(2+r1);Fy-=r2*(2+r2);Fz-=r3*(2+r3);
   }
   double here=((1+y)*fy+(1+z)*fz)/16-grad;
   double there=((1+Y)*Fy+(1+Z)*Fz-(1+X)*Fx)/16;
   grad+=.5*w*(here+(radius>0?-there:there));
 }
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
KERNEL void split(const double*a,const double*b,double*s,double*p,int nr,int nz){
#ifdef CPU
 for(long k=0;k<125L*nr*nz;k++){
#else
 long k=(long)blockIdx.x*blockDim.x+threadIdx.x;
 if(k>=125L*nr*nz)return;
#endif
 s[k]=(k%nz>nz/2)?a[k]:0;
 p[k]=(k%nz>nz/2)?b[k]:0;
#ifdef CPU
 }
#endif
}
int main(int argc,char**argv){
 if(argc!=6 || !getenv("SPLIT_RADIUS"))return 1;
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
 double radius=atof(getenv("SPLIT_RADIUS"));
 double *src,*prev;
#ifdef CPU
 vector<double> xs(N),xp(N);src=xs.data();prev=xp.data();
 split(a,b,src,prev,nr,nz);
#else
 CK(cudaMalloc(&src,8*N));CK(cudaMalloc(&prev,8*N));
 split<<<(N+255)/256,256>>>(a,b,src,prev,nr,nz);
#endif
 if((nz/2)*h<D/2+fabs(radius)+8)return 9;
 int count=D>0?2:1;
 int half=lround(48/h),width=2*half+1;
 int out[3]={count,T,width};fwrite(out,4,3,stdout);
 vector<double> y(125L*width);
 for(int t=0;t<=T*stride;t++){
   if(t%stride==0)for(int g=0;g<count;g++){
      int j=nz/2+(2*g-1)*lround(D/(2*h))-half;
      if(j<0||j+width>nz)return 7;
#ifdef CPU
      for(int q=0;q<125;q++)copy_n(a+q*n+j,width,y.data()+q*width);
#else
      CK(cudaMemcpy2D(y.data(),8*width,a+j,n*8,8*width,125,cudaMemcpyDeviceToHost));
#endif
      if(fwrite(y.data(),8,y.size(),stdout)!=y.size())return 8;
   }
   if(t==T*stride)break;
#ifdef CPU
   step(a,b,d,nr,nz,L,1/(12*dr*dr),1/(h*h),dt,!t,lin,src,radius,h,dr,D);
   step(src,prev,d,nr,nz,L,1/(12*dr*dr),1/(h*h),dt,!t,lin,nullptr,0,h,dr,D);
#else
   step<<<dim3((n+255)/256,125),256>>>(a,b,d,nr,nz,L,1/(12*dr*dr),1/(h*h),dt,!t,lin,src,radius,h,dr,D);
   step<<<dim3((n+255)/256,125),256>>>(src,prev,d,nr,nz,L,1/(12*dr*dr),1/(h*h),dt,!t,lin,nullptr,0,h,dr,D);
#endif
   swap(a,b);swap(src,prev);
 }
}
