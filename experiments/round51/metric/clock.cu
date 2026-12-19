#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
#define CK(expr) do{cudaError_t c=(expr);if(c!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(c));exit(1);}}while(0)
struct Obs {double center,proj,core,outer;};
__global__ void init(int L,int Z,double h,double C,double S,double d,double* u,double* old){
 int i=blockDim.x*blockIdx.x+threadIdx.x;if(i>=L*L*Z)return;
 int x=i%L-L/2,y=i/L%L-L/2;double w=h*(i/(L*L)-Z/2),r=x*x+y*y+w*w,b=x*x+y*y+(w+d)*(w+d);
 u[i]=old[i]=(r<=144?C*exp(-r*.05):0.)+(b<=25?S*exp(-b/8):0.);
}
__global__ void step(int L,int Z,double h,double dt,double *u,double *old){
 int i=blockDim.x*blockIdx.x+threadIdx.x,l=L*L,N=l*Z;if(i>=N)return;
 int x=i%L,y=i/L%L,w=i/l;
 double f=u[i],s=u[x?i-1:i+L-1]+u[x==L-1?i-L+1:i+1]+u[y?i-L:i+l-L]+u[y==L-1?i-l+L:i+L]-4*f;
 s+=(u[w?i-l:i+N-l]+u[w==Z-1?i+l-N:i+l]-2*f)/(h*h);
 old[i]=2*f-old[i]+dt*dt*(s-f+(f?.2*f*log(fabs(f)):0.));
}
__global__ void sample(int L,int Z,int n,double h,double dt,double* u,double* p,Obs* store){
 __shared__ Obs obs[256];
 int t=threadIdx.x,i=blockDim.x*blockIdx.x+t,x=i%25-12,y=i/25%25-12,w=i/625-n;
 double r=x*x+y*y+h*h*w*w;
 Obs a={};
 if(r<=144){
  int j=((w+Z/2)*L+y+L/2)*L+x+L/2;
  double f=u[j],g=(f-p[j])/dt;
  a.center=r==0?f:0.;a.proj=f*exp(-r*.05)*h;
  a.core=r<=64?h*(f*f+g*g):0.;a.outer=h*(f*f+g*g);
 }
 obs[t]=a;__syncthreads();
 for(int k=128;k>0;k/=2){
  if(t<k){auto v=obs[t+k];obs[t].center+=v.center;obs[t].proj+=v.proj;obs[t].core+=v.core;obs[t].outer+=v.outer;}__syncthreads();
 }
 if(!t)store[blockIdx.x]=obs[0];
}
void set(int L,double h,double dt,double d,int extended){
 int Z=round(L/h),N=L*L*Z,T=round(80/dt),n=round(12/h),H=((2*n+1)*625+255)/256,B=(N+255)/256;
 double *u,*p;Obs *out;CK(cudaMalloc(&u,8ULL*N));CK(cudaMalloc(&p,8ULL*N));CK(cudaMalloc(&out,32ULL*(T+1)*H));
 vector<Obs> data((T+1)*H);
 for(double C:{0.,1.,-1.,.4,-.4})for(double S:{0.,.03,.003,.0003,.00003,-.003}){
    if(!extended&&S!=.003&&S!=0.)continue;
    init<<<B,256>>>(L,Z,h,C,S,d,u,p);
    for(int t=0;t<=T;t++){
       sample<<<H,256>>>(L,Z,n,h,dt,u,p,out+t*H);
       if(t!=T){step<<<B,256>>>(L,Z,h,dt,u,p);swap(u,p);}
    }
    CK(cudaGetLastError());CK(cudaMemcpy(data.data(),out,data.size()*sizeof(Obs),cudaMemcpyDeviceToHost));
    for(int t=0;t<=T;t++){
       Obs a={};
       for(int i=0;i<H;i++){auto v=data[t*H+i];a.center+=v.center;a.proj+=v.proj;a.core+=v.core;a.outer+=v.outer;}
       if(!isfinite(a.center+a.proj+a.outer))exit(2);
       printf("%d %.6g %.6g %.6g %.6g %.6g %d %.17g %.17g %.17g %.17g\n",L,h,dt,d,C,S,t,a.center,a.proj,a.core,a.outer);
    }
    fflush(stdout);
 }
 CK(cudaFree(u));CK(cudaFree(p));CK(cudaFree(out));
 fprintf(stderr,"Completed L%d h%g dt%g d%g\n",L,h,dt,d);
}
int main(int argc,char**argv){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 1;
 if(argc==1){set(120,1,.2,20,1);set(80,1,.2,20,0);set(160,1,.2,20,0);}
 else{
   for(double t:{.1,.05,.025})set(80,1,t,20,0);
   for(double h:{.5,.25})set(80,h,.05,20,0);
   set(120,1,.2,25,0);set(120,1,.2,30,0);
   set(120,1,.05,20,0);
 }
}
