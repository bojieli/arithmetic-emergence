#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <vector>
#define CK(q) do{auto e=(q);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ double speed[5]={.45,.65,.9,1.1,1.45};
__global__ void step(const double*a,double*b,int n,double h,double dt,int it,double*o,int stride,bool frozen){
 int p=blockIdx.x*blockDim.x+threadIdx.x,j=blockIdx.y;
 if(p>=n)return;
 int k=j*n*5;
 double u[5],f[5],v=0;
 for(int i=0;i<5;i++){u[i]=a[k+i*n+p];f[i]=u[i]*(2+u[i]);}
 for(int i=0;i<5;i++){
 const double*x=a+k+i*n;
 double cr=speed[(i+(frozen?0:p))%5],cl=speed[(i+(frozen?0:p+4))%5];
 double g=(cr*cr*(x[(p+1)%n]-u[i])+cl*cl*(x[(p+n-1)%n]-u[i]))/(h*h)-(1+u[i])*(2*f[i]-f[(i+1)%5]-f[(i+4)%5])/16;
 int z=k+i*n+p;
 b[z]=it?2*u[i]-b[z]+dt*dt*g:u[i]+.5*dt*dt*g;
 if(p==0&&it%stride==0)v+=u[i]*cos(2*M_PI*(j%3)*i/5)*.2;
 }
 if(p==0&&it%stride==0)o[(it/stride)*18+j]=v;
}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=h/2;int frozen=atoi(argv[2]);
 int n=lround(40/h),nt=lround(400/dt),stride=lround(.1/dt);
 std::vector<double>x(n*90),s((nt/stride+1)*18);int modes[3]={2,5,9};
 for(int j=0;j<18;j++)for(int i=0;i<5;i++)for(int p=0;p<n;p++)
 x[(j*5+i)*n+p]=(j<9?1e-5:.01)*cos(2*M_PI*(j%3)*i/5)*cos(2*M_PI*modes[j/3%3]*p/n);
 double*a,*b,*o;CK(cudaMalloc(&a,x.size()*8));CK(cudaMalloc(&b,x.size()*8));CK(cudaMalloc(&o,s.size()*8));CK(cudaMemcpy(a,x.data(),x.size()*8,cudaMemcpyHostToDevice));
 for(int it=0;it<=nt;it++){step<<<dim3((n+127)/128,18),128>>>(a,b,n,h,dt,it,o,stride,frozen);std::swap(a,b);}
 CK(cudaMemcpy(s.data(),o,s.size()*8,cudaMemcpyDeviceToHost));
 for(int t=0;t<=nt/stride;t++){printf("%.1f",.1*t);for(int j=0;j<18;j++)printf(" %.16g",s[t*18+j]);puts("");}
}
