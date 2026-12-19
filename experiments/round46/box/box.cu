#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#define CHECK(x) do {cudaError_t z=(x);if(z!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(z));exit(1);}}while(0)
__global__ void step(const double* __restrict__ u,double* __restrict__ prev,int m,int n,int N){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=N)return;
 int r=i%5,j=i/5,x=j%m,y=j/m%m,w=j/(m*m);
 int a=5*m,b=m*a;
 double q=u[i],s=u[i+(x==m-1?5-a:5)]+u[i+(x?-5:a-5)];
 s+=u[i+(y==m-1?a-b:a)+(r+x)%5-r];
 s+=u[i+(y?-a:b-a)+(r+m-x)%5-r];
 s+=u[i+(w==n-1?b-N:b)];
 s+=u[i+(w?-b:N-b)];
 prev[i]=2*q-prev[i]+.04*(s+(-7+.1*log(fmax(q*q,1e-100)))*q);
}
__global__ void sample(const double *u,double *buf,int t,int m,int n){
 int r=threadIdx.x%5,k=threadIdx.x/5;
 int j=k==0?0:k==1?3:k==2?3*m:3*m*m;
 buf[20*t+threadIdx.x]=u[5*j+r];
}
void test(int m,int n,int T){
 int N=5*m*m*n;
 double *a,*b,*buf;
 CHECK(cudaMalloc(&a,N*sizeof(double)));CHECK(cudaMalloc(&b,N*sizeof(double)));
 CHECK(cudaMalloc(&buf,20*(T+1)*sizeof(double)));
 std::vector<double> out(20*(T+1));
 for(int run=1;run<=3;run++){
   CHECK(cudaMemset(a,0,N*sizeof(double)));CHECK(cudaMemset(b,0,N*sizeof(double)));
   double source=1,probe=.1;
   if(run&1)CHECK(cudaMemcpy(a,&source,8,cudaMemcpyHostToDevice));
   if(run&2)CHECK(cudaMemcpy(a+5*m*m*(n-3),&probe,8,cudaMemcpyHostToDevice));
   for(int t=0;t<=T;t++){
     sample<<<1,20>>>(a,buf,t,m,n);
     if(t!=T){step<<<(N+255)/256,256>>>(a,b,m,n,N);double* temp=a;a=b;b=temp;}
   }
   CHECK(cudaGetLastError());CHECK(cudaMemcpy(out.data(),buf,out.size()*8,cudaMemcpyDeviceToHost));
   for(int t=0;t<=T;t++){
     printf("%d %d %d %d",m,n,run,t);
     for(int j=0;j<20;j++){double x=out[20*t+j];if(!std::isfinite(x))exit(2);printf(" %.17g",x);}
     puts("");
   }
   fflush(stdout);
 }
 CHECK(cudaFree(a));CHECK(cudaFree(b));CHECK(cudaFree(buf));
 fprintf(stderr,"done %d %d %d\n",m,n,N);
}
int main(){
 size_t freeB,totalB; CHECK(cudaMemGetInfo(&freeB,&totalB));if(freeB<12ULL*1024*1024*1024)return 3;
 test(10,9,240);test(160,9,240);for(int m:{10,20,40,80,160,320})test(m,m+1,240);
 for(int m:{10,20,40,80}){test(160,m+1,240);test(m,161,240);}
}
