#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#define CHECK(x) do {cudaError_t z=(x);if(z!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(z));exit(1);}}while(0)
__global__ void step(const double* __restrict__ u,double* __restrict__ prev,int m,int n,int N,int p,int c){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=N)return;
 int r=i%p,j=i/p,x=j%m,y=j/m%m,w=j/(m*m);
 int a=p*m,b=m*a;
 double q=u[i],s=u[i+(x==m-1?p-a:p)]+u[i+(x?-p:a-p)];
 s+=u[i+(y==m-1?a-b:a)+(r+c*x)%p-r];
 s+=u[i+(y?-a:b-a)+(r+c*(m-x))%p-r];
 s+=u[i+(w==n-1?b-N:b)];
 s+=u[i+(w?-b:N-b)];
 prev[i]=2*q-prev[i]+.04*(s+(-7+.1*log(fmax(q*q,1e-100)))*q);
}
__global__ void sample(const double *u,double *buf,int t,int m,int n,int p){
 int r=threadIdx.x%p,k=threadIdx.x/p;
 int j=k==0?0:k==1?3:k==2?3*m:3*m*m;
 buf[4*p*t+threadIdx.x]=u[p*j+r];
}
__global__ void fill(double* a,double* b,int N,double x){
int i=blockIdx.x*blockDim.x+threadIdx.x;if(i<N)a[i]=b[i]=x;
}
void test(int m,int n,int T,int p,int c,double base,double strength){
 int N=p*m*m*n;
 double *a,*b,*buf;
 CHECK(cudaMalloc(&a,N*sizeof(double)));CHECK(cudaMalloc(&b,N*sizeof(double)));
 CHECK(cudaMalloc(&buf,4*p*(T+1)*sizeof(double)));
 std::vector<double> out(4*p*(T+1));
 for(int run=0;run<=3;run++){
   CHECK(cudaMemset(a,0,N*sizeof(double)));CHECK(cudaMemset(b,0,N*sizeof(double)));
   fill<<<(N+255)/256,256>>>(a,b,N,base);double source=base+strength,probe=base+.1;
   if(run&1)CHECK(cudaMemcpy(a,&source,8,cudaMemcpyHostToDevice));
   if(run&2)CHECK(cudaMemcpy(a+p*m*m*(n-3),&probe,8,cudaMemcpyHostToDevice));
   for(int t=0;t<=T;t++){
     sample<<<1,4*p>>>(a,buf,t,m,n,p);
     if(t!=T){step<<<(N+255)/256,256>>>(a,b,m,n,N,p,c);double* temp=a;a=b;b=temp;}
   }
   CHECK(cudaGetLastError());CHECK(cudaMemcpy(out.data(),buf,out.size()*8,cudaMemcpyDeviceToHost));
   for(int t=0;t<=T;t++){
     printf("%d %d %d %d %d %d",m,n,int(10*base),int(2*strength),run,t);
     for(int j=0;j<4;j++){double sum=0,val=0;for(int r=0;r<p;r++){double x=out[4*p*t+j*p+r];if(!std::isfinite(x))exit(2);sum+=x;val+=x*x;}printf(" %.12g",sum);}
     puts("");
   }
   fflush(stdout);
 }
 CHECK(cudaFree(a));CHECK(cudaFree(b));CHECK(cudaFree(buf));
 fprintf(stderr,"done %d %d %d\n",m,n,N);
}
int main(int argc,char**argv){
 size_t freeB,totalB; CHECK(cudaMemGetInfo(&freeB,&totalB));if(freeB<12ULL*1024*1024*1024)return 3;
 int i=atoi(argv[1]);double b[]={0.,.5,1.,2.};for(double strength:{1.,.5})for(int m:{160,240,320,80}){
 test(m,m+1,1800,5,1,b[i],strength);
 if(m<320){test(m,321,1800,5,1,b[i],strength);test(320,m+1,1800,5,1,b[i],strength);}
 }
}
