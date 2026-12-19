#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cuda_runtime.h>
#define ck(x) do{auto e=(x);if(e){fprintf(stderr,"%s %d\n",cudaGetErrorString(e),__LINE__);exit(2);}}while(0)
__global__ void step(const double* __restrict__ x,double* __restrict__ v, double* __restrict__ out,int R,int Z,double h,double dt,double kt,double impulse){
 int idx=blockIdx.x*blockDim.x+threadIdx.x;
 int i=idx/Z,j=idx%Z;
 if(i>=R)return;
 if(i>=R-2||j<2||j>=Z-2){for(int k=0;k<25;k++){int pos=k*R*Z+idx;out[pos]=x[pos]+dt*v[pos];}return;}
 int S=R*Z;
 double z=(j-Z/2)*h;
 double r=hypot(z,i*h);
 double force=impulse*z*pow(cos(fmin(1.,fmax(0.,(r-50.)/30.))*1.5707963267948966),2.);
 #pragma unroll
 for(int u=0;u<5;u++){
  double b[5],sum=0;
  #pragma unroll
  for(int k=0;k<5;k++){double t=x[(5*u+k)*S+idx];b[k]=t*(2+t);sum+=t;}
  #pragma unroll
  for(int k=0;k<5;k++){
   int n=(5*u+k)*S+idx;
   double t=x[((5*u+k+5)%25)*S+idx],q=x[((5*u+k+20)%25)*S+idx];
   const double*a=x+n;
   double grad=(1+*a)*(4*b[k]-b[(k+u)%5]-b[(k+5-u)%5]-t*(2+t)-q*(2+q))/16;
   double zz=16*(a[1]+a[-1])-30*(*a)-a[2]-a[-2];
   double rr=i==0?2*(32*a[Z]-30*(*a)-2*a[2*Z]):
       16*(a[Z]+a[-Z])-30*(*a)-a[2*Z]-a[i==1?0:-2*Z]+(8*(a[Z]-a[-Z])-a[2*Z]+a[i==1?0:-2*Z])/i;
   double vel=v[n]+kt*((zz+rr)/(12*h*h)-grad)+force*(*a-.2*sum);
   v[n]=vel;out[n]=*a+dt*vel;
  }
 }
}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),D=atof(argv[5]),lam=atof(argv[6]),T=atof(argv[7]);
 int R=atoi(argv[3]),Z=atoi(argv[4]);size_t size=25L*R*Z*8;
 double *x,*v,*out,*ax,*p=(double*)malloc(size);
 ck(cudaMalloc(&x,size));ck(cudaMalloc(&v,size));ck(cudaMalloc(&out,size));
 if(fread(p,1,size,stdin)!=size)return 3;
 ck(cudaMemcpy(x,p,size,cudaMemcpyHostToDevice));ck(cudaMemcpy(out,p,size,cudaMemcpyHostToDevice));
 if(fread(p,1,size,stdin)!=size)return 3;ck(cudaMemcpy(v,p,size,cudaMemcpyHostToDevice));
 int stride=lround(.5/dt),N=lround(T/dt),logs=N/stride+1;
 ck(cudaMalloc(&ax,logs*25L*Z*8));
 for(int i=0;i<=N;i++){
    if(i%stride==0)ck(cudaMemcpy2DAsync(ax+i/stride*25L*Z,Z*8,x,Z*R*8,Z*8,25,cudaMemcpyDeviceToDevice));
    if(i==N)break;
    double imp=D==0?(i==0?lam:0):(i*dt<D?lam*dt*2*pow(sin(M_PI*i*dt/D),2.)/D:0);
    step<<<(R*Z+127)/128,128>>>(x,v,out,R,Z,h,dt,i?dt:dt/2,imp);
    double*t=x;x=out;out=t;
 }
 ck(cudaGetLastError());
 double*b=(double*)malloc(logs*25L*Z*8);ck(cudaMemcpy(b,ax,logs*25L*Z*8,cudaMemcpyDeviceToHost));fwrite(b,8,logs*25L*Z,stdout);
}
