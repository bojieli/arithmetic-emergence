#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
#ifdef CPU
#define DEV
#define K
#else
#include <cuda_runtime.h>
#define DEV __constant__
#define K __global__
#define CK(call) do{auto e=(call); if(e!=cudaSuccess){fprintf(stderr,"line %d %s\n",__LINE__,cudaGetErrorString(e));exit(2);}}while(0)
#endif
DEV int ids[500];
DEV double v[125];
K void evolve(const double* a,double* b,const double *d,int n,int L,double ih,double dt,int j,int lin,int m) {
#ifdef CPU
 for(int run=0;run<m;run++)for(int q=0;q<125;q++)for(int i=0;i<n;i++){
#else
 int run=blockIdx.z,q=blockIdx.y,i=threadIdx.x+blockDim.x*blockIdx.x;
 if(i>=n)return;
#endif
 int k=(run*125+q)*n+i;
 double u=a[k],f=4*u*(lin?2:2+u);
 for(int t=0;t<4;t++){
  double w=a[(run*125+ids[4*q+t])*n+i];
  f-=w*(lin?2:2+w);
 }
 const double *z=d+(run*125+q)*L;
 int r=i%L;
 double acc=(z[r]*(a[k+(i==n-1?1-n:1)]-u)+z[r?r-1:L-1]*(a[k+(i? -1:n-1)]-u))*ih-(lin?1:1+u)*f/16;
 b[k]=j?2*u-b[k]+dt*dt*acc:u+dt*b[k]+.5*dt*dt*acc;
#ifdef CPU
 }
#endif
}
K void readProbe(const double*a,double*out,int j,int m,int n){
#ifdef CPU
 for(int run=0;run<m;run++){
#else
 int run=threadIdx.x;
 if(run>=m)return;
#endif
 double s=0,r=0;
 for(int q=0;q<125;q++){
  double u=a[(run*125+q)*n+n/2];
  s+=u;r+=v[q]*u;
 }
 out[(j*m+run)*2]=s/125;
 out[(j*m+run)*2+1]=r/125;
#ifdef CPU
 }
#endif
}
template<class T>void readin(T *a,int n){
 if(fread(a,sizeof(T),n,stdin)!=(size_t)n)exit(5);
}
int main(){
 int h[8],id[500];double vv[125];readin(h,8);readin(id,500);readin(vv,125);
 int n=h[0],L=h[1],nt=h[2],rate=h[3],m=h[4],batches=h[5],lin=h[6],inv=h[7];
 int N=n*m*125,S=m*L*125,O=2*(nt+1)*m;
 double dt=1./rate,ih=double(inv)*inv;
 vector<double>A(N),B(N),D(S),R(O),src(n*m);
 double*a,*b,*d,*z;
#ifdef CPU
 copy(id,id+500,ids);copy(vv,vv+125,v);a=A.data();b=B.data();d=D.data();z=R.data();
#else
 CK(cudaMemcpyToSymbol(ids,id,sizeof(id)));CK(cudaMemcpyToSymbol(v,vv,sizeof(vv)));
 CK(cudaMalloc(&a,8L*N));CK(cudaMalloc(&b,8L*N));CK(cudaMalloc(&d,8L*S));CK(cudaMalloc(&z,8L*O));
#endif
 for(int batch=0;batch<batches;batch++){
  readin(D.data(),S);readin(src.data(),n*m);
  fill(A.begin(),A.end(),0.);
  for(int r=0;r<m;r++)for(int q=0;q<125;q++)for(int i=0;i<n;i++)B[(r*125+q)*n+i]=src[r*n+i]*vv[q];
#ifdef CPU
  a=A.data();b=B.data();
#else
  CK(cudaMemcpy(a,A.data(),8L*N,cudaMemcpyHostToDevice));CK(cudaMemcpy(b,B.data(),8L*N,cudaMemcpyHostToDevice));CK(cudaMemcpy(d,D.data(),8L*S,cudaMemcpyHostToDevice));
#endif
  for(int j=0;j<=nt*rate/2;j++){
#ifdef CPU
   if(j%(rate/2)==0)readProbe(a,z,j/(rate/2),m,n);
   evolve(a,b,d,n,L,ih,dt,j,lin,m);
#else
   if(j%(rate/2)==0)readProbe<<<1,m>>>(a,z,j/(rate/2),m,n);
   evolve<<<dim3((n+255)/256,125,m),256>>>(a,b,d,n,L,ih,dt,j,lin,m);
#endif
   swap(a,b);
  }
#ifndef CPU
  CK(cudaMemcpy(R.data(),z,8L*O,cudaMemcpyDeviceToHost));
#endif
  if(fwrite(R.data(),8,O,stdout)!=(size_t)O)return 4;
  fflush(stdout);
 }
}
