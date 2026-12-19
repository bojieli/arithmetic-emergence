#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <vector>
#define CK(q) do{auto e=(q);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ double speed[5]={.45,.65,.9,1.1,1.45};
__global__ void step(const double*a,double*b,int n,double h,double dt,int it,double*o,int stride,int frozen){
 int p=blockIdx.x*blockDim.x+threadIdx.x,j=blockIdx.y;
 if(p>=n)return;
 int k=j*n*5;
 double u[5],f[5],v=0;
 for(int i=0;i<5;i++){u[i]=a[k+i*n+p];f[i]=u[i]*(2+u[i]);}
 for(int i=0;i<5;i++){
 const double*x=a+k+i*n;
 double cr=speed[(i+(frozen?0:p))%5],cl=speed[(i+(frozen?0:p+4))%5];
 if(frozen==2)cr=cl=.712768189823743;
 double g=(cr*cr*(x[(p+1)%n]-u[i])+cl*cl*(x[(p+n-1)%n]-u[i]))/(h*h)-(1+u[i])*(2*f[i]-f[(i+1)%5]-f[(i+4)%5])/16;
 int z=k+i*n+p;
 b[z]=it?2*u[i]-b[z]+dt*dt*g:u[i]+.5*dt*dt*g;
 if(p%(n/8)==0&&it%stride==0)o[((it/stride)*24+j)*40+5*(p/(n/8))+i]=u[i];
 }
 
}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=h/2;int frozen=atoi(argv[2]);
 int n=lround(40/h),nt=lround(400/dt),stride=lround(.1/dt);
 std::vector<double>x(n*120),s((nt/stride+1)*24*40);int modes[3]={2,5,9};
 for(int j=0;j<24;j++)for(int i=0;i<5;i++)for(int p=0;p<n;p++)
 x[(j*5+i)*n+p]=(j<12?.01:.03)*cos(2*M_PI*(j%3)*i/5)*(j%12>=9 ? sin(2*M_PI*5*p/n)*pow(.5+.5*cos(2*M_PI*p/n),18) : cos(2*M_PI*modes[j%12/3]*p/n));
 double*a,*b,*o;CK(cudaMalloc(&a,x.size()*8));CK(cudaMalloc(&b,x.size()*8));CK(cudaMalloc(&o,s.size()*8));CK(cudaMemcpy(a,x.data(),x.size()*8,cudaMemcpyHostToDevice));
 for(int it=0;it<=nt;it++){step<<<dim3((n+127)/128,24),128>>>(a,b,n,h,dt,it,o,stride,frozen);std::swap(a,b);}
 CK(cudaMemcpy(s.data(),o,s.size()*8,cudaMemcpyDeviceToHost));
 fwrite(s.data(),8,s.size(),stdout);
}
