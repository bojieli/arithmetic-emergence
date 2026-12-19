#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#define CHECK(q) do{cudaError_t err=(q);if(err!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(err));exit(1);}}while(0)
__global__ void step(const double*a,double*b,int n,double h,double dt,int it,double*o,int stride){
 int p=blockIdx.x*blockDim.x+threadIdx.x,j=blockIdx.y;
 if(p>=n)return;
 int k=j*n*5;
 double l[5],f[5],u[5],mean=0;
 for(int i=0;i<5;i++){
 const double*x=a+k+i*n;
 u[i]=x[p];f[i]=u[i]*(2+u[i]);
 l[i]=(16*(x[(p+1)%n]+x[(p+n-1)%n])-30*u[i]-x[(p+2)%n]-x[(p+n-2)%n])/(12*h*h);
 mean+=l[i]*.2;
 }
 double v=0;
 for(int i=0;i<5;i++){
 double g=.49*l[i]+(j>=12?0.:.51*mean)-(1+u[i])*(2*f[i]-f[(i+1)%5]-f[(i+4)%5])/16;
 int z=k+i*n+p;
 b[z]=it?2*u[i]-b[z]+dt*dt*g:u[i]+.5*dt*dt*g;
 v+=u[i]*(i==0?1.:(i==1||i==4?-.80901699437494745:.30901699437494745))*.4;
 }
 if(p==3*n/4&&it%stride==0)o[(it/stride)*15+j]=v;
}
int main(int argc,char**argv){
 int D=atoi(argv[1]);double h=atof(argv[2]),dt=h/4;
 int n=lround(4*D/h),nt=lround((1.5*D+20)/dt),stride=lround(.1/dt);
 std::vector<double>x(n*75),s((nt/stride+1)*15);
 for(int j=0;j<15;j++)for(int i=0;i<5;i++)for(int p=0;p<n;p++){
 auto bump=[](double t){return fabs(t)>=4?0.:pow(1-t*t/16,6);};
 double src=(j%3==0?0:j%3==1?1:-1)*(j/3==1?.015:.03),rec=j/3==2?.015:(j/3==3?0.:.03);
 x[(j*5+i)*n+p]=src*cos(2*M_PI*i/5)*bump(p*h-2*D)+rec*cos(4*M_PI*i/5)*bump(p*h-3*D);}
 double*a,*b,*o;CHECK(cudaMalloc(&a,x.size()*8));CHECK(cudaMalloc(&b,x.size()*8));CHECK(cudaMalloc(&o,s.size()*8));CHECK(cudaMemcpy(a,x.data(),x.size()*8,cudaMemcpyHostToDevice));
 for(int it=0;it<=nt;it++){step<<<dim3((n+127)/128,15),128>>>(a,b,n,h,dt,it,o,stride);std::swap(a,b);}
 CHECK(cudaMemcpy(s.data(),o,s.size()*8,cudaMemcpyDeviceToHost));
 for(int t=0;t<=nt/stride;t++){printf("%.1f",.1*t);for(int j=0;j<15;j++)printf(" %.16g",s[t*15+j]);puts("");}
}
