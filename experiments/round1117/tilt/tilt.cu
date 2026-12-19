// R1092 cylindrical stencil. One thread per grid point for the exact R1101 sector.
#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
#define CHECK(cmd) do{cudaError_t err=(cmd);if(err!=cudaSuccess){fprintf(stderr,"CUDA %s\n",cudaGetErrorString(err));exit(2);}}while(0)
struct G{ int nr,nz,n,lo,i10,half,sep;double h,dt,dh,left,right,rad,vel,bit,dt2;};
#include "tilt.h"
// Include tilt.h in the existing R1109 harmonic.cu translation unit.
// Replace only the init kernel and host call, keeping all evolution unchanged.
__global__ void init(double*x,double*y,G g,const double* table){
 int p=blockIdx.x*blockDim.x+threadIdx.x;
 if(p>=g.n)return;
 double r=g.h*(p/g.nz),z=g.h*((p%g.nz)-g.lo);
 double u[5],v[5];
 tilted(table,r,z,g.vel,u,v);
 for(int k=0;k<5;k++){x[k*g.n+p]=u[k];y[k*g.n+p]=v[k];}
}
template<bool FREE,bool read> __global__ void step(const double* __restrict__ x,double* __restrict__ old,G g,int it,double *e,double *trace,int center,int record,bool energy){
 int p=blockIdx.x*blockDim.x+threadIdx.x;
 if(p>=g.n)return;
 int i=p/g.nz,j=p%g.nz,nz=g.nz;
 if(i>=g.nr-2||j<2||j>=nz-2){if(read&&energy)e[p]=0;return;}
 double s=max(0.,max((abs((j-g.lo)*g.h-.5*(g.right-g.left))-.5*(g.left+g.right)+800)/800,(i*g.h-g.rad+800)/800));
 double sig=0.;
 double V[5],Q[5];
 #pragma unroll
 for(int k=0;k<5;k++){double z=x[k*g.n+p];V[k]=z;Q[k]=FREE?z:z*(2+z);}
 double E=0,qr=0,qi=0,pr=0,pi=0,mn=0,qr2=0,qi2=0,pr2=0,pi2=0,p0=0;
 bool sensor=read&&i==g.i10&&abs(j-center)<=g.half;
 #pragma unroll
 for(int k=0;k<5;k++){
  int off=k*g.n+p;
  const double*q=x+off;
  double v=V[k],next=Q[(k+1)%5],D=2*Q[k]-next-Q[(k+4)%5];
  double grad=FREE?.125*D:(1+v)*D/16;
  double zz=16*(q[-1]+q[1])-30*v-q[-2]-q[2];
  double rr,ur;
  if(i==0){rr=2*(32*q[nz]-30*v-2*q[2*nz]);ur=0;}
  else{
    double m=q[i==1?0:-2*nz];
    ur=8*(q[nz]-q[-nz])-q[2*nz]+m;
    rr=16*(q[-nz]+q[nz])-30*v-q[2*nz]-m+ur/i;
  }
  double acc=(zz+rr)*g.dh-grad;
  double back=old[off];
  double fwd=!it?v+g.dt*(back*(1-sig)+.5*g.dt*acc):(2*v-(1-sig)*back+g.dt2*acc)/(1+sig);
  if(read){
   double vel=it?(fwd-back)/(2*g.dt):back;
   if(energy){
    double uz=8*(q[1]-q[-1])+q[-2]-q[2],b=Q[k]-next;
    E+=.5*(vel*vel+(uz*uz+ur*ur)*g.dh/12)+b*b*(FREE?1./16:1./64);
   }
   if(sensor){
    double c=cos(2*M_PI*k/5),d=-sin(2*M_PI*k/5);
    qr+=v*c;qi+=v*d;pr+=vel*c;pi+=vel*d;mn+=v;
    double c2=cos(4*M_PI*k/5),d2=-sin(4*M_PI*k/5);
    qr2+=v*c2;qi2+=v*d2;pr2+=vel*c2;pi2+=vel*d2;p0+=vel;
   }
  }
  old[off]=fwd;
 }
 if(read&&energy)e[p]=E*.2;
 if(sensor){
   double *w=trace+((size_t)record*(g.half*2+1)+j-center+g.half)*10;
   w[0]=qr*.2;w[1]=qi*.2;w[2]=pr*.2;w[3]=pi*.2;w[4]=mn*.2;
   w[5]=qr2*.2;w[6]=qi2*.2;w[7]=pr2*.2;w[8]=pi2*.2;w[9]=p0*.2;
 }
}
int main(int argc,char**argv){
 if(argc!=8)return 1;
 int T=atoi(argv[1]);double h=atof(argv[2]),dt=atof(argv[3]),v=atof(argv[4]),b=atof(argv[5]);
 int linear=atoi(argv[6]),pad=atoi(argv[7]);
 int L=pad,U=pad; int R=4800;
 int nr=lround(R/h)+1,nz=lround((L+U)/h)+1,n=nr*nz,half=lround(240/h),H=lround(160/h)+1,B=lround(360/h);
 G g={nr,nz,n,int(lround(L/h)),int(lround(10/h)),half,0,h,dt,1/(12*h*h),double(L),double(U),double(R),v,b,dt*dt};
 size_t traceN=(T+1L)*(2*half+1)*10;
 size_t bytes=(11L*n+traceN)*8;
 fprintf(stderr,"GB %.6f n=%d\n",bytes/1.e9,n);
 if(bytes>7600000000L)return 4;
 double *x,*u,*e,*trace;
 CHECK(cudaMalloc(&e,n*8L));CHECK(cudaMalloc(&x,40L*n));CHECK(cudaMalloc(&u,40L*n));CHECK(cudaMalloc(&trace,8L*traceN));
 int blocks=(n+255)/256;
 
if(fabs(g.vel)>.3||g.bit!=1)return 17;
std::vector<double> tab(729*605*5);
FILE* fp=fopen("rest.bin","rb");
if(!fp||fread(tab.data(),8,tab.size(),fp)!=tab.size()||fgetc(fp)!=EOF)return 18;
fclose(fp);
double *gpuTab;
CHECK(cudaMalloc(&gpuTab,tab.size()*8));
CHECK(cudaMemcpy(gpuTab,tab.data(),tab.size()*8,cudaMemcpyHostToDevice));
init<<<blocks,256>>>(x,u,g,gpuTab);
CHECK(cudaDeviceSynchronize());
CHECK(cudaFree(gpuTab));

 int stride=lround(1/dt);
 vector<double> buf(max(size_t(n),traceN));
 for(int t=0;t<=T*stride;t++){
  int r=t/stride,center=g.lo+lround(v*r/h);
  if(t%stride==0){
   if(linear)step<true,true><<<blocks,256>>>(x,u,g,t,e,trace,center,r,r%100==0);
   else step<false,true><<<blocks,256>>>(x,u,g,t,e,trace,center,r,r%100==0);
   if(r%100==0){
    if(!t){
     CHECK(cudaMemcpy(buf.data(),e,8L*n,cudaMemcpyDeviceToHost));
     double energy=0;
     for(int i=0;i<nr;i++)for(int j=0;j<nz;j++)energy+=buf[i*nz+j]*2*M_PI*h*h*h*(i?double(i):.125);
     fwrite(&energy,8,1,stdout);
    }
    CHECK(cudaMemcpy2D(buf.data(),8L*(2*B+1),e+center-B,8L*nz,8L*(2*B+1),H,cudaMemcpyDeviceToHost));
    fwrite(buf.data(),8L*H*(2*B+1),1,stdout);
    fprintf(stderr,"t=%d\n",r);
   }
  }else if(linear)step<true,false><<<blocks,256>>>(x,u,g,t,e,trace,center,r,false);
  else step<false,false><<<blocks,256>>>(x,u,g,t,e,trace,center,r,false);
  swap(x,u);
 }
 CHECK(cudaGetLastError());
 CHECK(cudaMemcpy(buf.data(),trace,8L*traceN,cudaMemcpyDeviceToHost));
 fwrite(buf.data(),8L,traceN,stdout);
}
