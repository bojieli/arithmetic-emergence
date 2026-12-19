#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#define CHECK(x) do {cudaError_t z=(x);if(z!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(z));exit(1);}}while(0)
using ll=long long;
__global__ void step(const double* __restrict__ u,double* __restrict__ prev,int L,int R){
 int w=(int)blockIdx.y-R,y=blockIdx.x,left=R-abs(w)-y;
 if(left<0)return;
 ll a=5*L,b=a*L,h=b*(w+(L-1))+a*y;
 for(int j=threadIdx.x;j<(left+1)*5;j+=blockDim.x){
   int x=j/5,r=j%5;
   ll i=h+j;
   int flip=(5-r)%5;
   double q=u[i],s=u[i+5]+u[x?i-5:i-r+5+flip];
   s+=u[i+a+(r+x)%5-r];
   int r1=(r+5-x%5)%5;
   s+=u[y?i-a+r1-r:i+a+(5-r1)%5-r];
   s+=u[i+b];s+=u[i-b];
   prev[i]=2*q-prev[i]+.04*(s+(-7+.1*log(fmax(q*q,1e-100)))*q);
 }
}
__global__ void sample(const double* u,double* buf,int t,int L){
 int j=threadIdx.x,k=j/5,r=j%5;
 ll b=5LL*L*L;
 buf[20*t+j]=u[(L-1)*b+r+(k==0?0:k==1?15:k==2?15*L:3*b)];
}
int main(int argc,char**argv){
 const int T=atoi(argv[1]),L=T/2+5;
 ll b=5LL*L*L,N=b*(2*L-1);
 double *a,*p,*buf;
 size_t freeB,totalB;CHECK(cudaMemGetInfo(&freeB,&totalB));if(freeB<16*N+4ULL*1024*1024*1024)return 3;
 CHECK(cudaMalloc(&a,N*8));CHECK(cudaMalloc(&p,N*8));CHECK(cudaMalloc(&buf,20*(T+1)*8));
 std::vector<double> out(20*(T+1));
 fprintf(stderr,"T %d, %lld double fields per slice\n",T,N);
 for(int k=1;k<=3;k++){
    CHECK(cudaMemset(a,0,N*8));CHECK(cudaMemset(p,0,N*8));double x=1,y=.1;
    if(k&1)CHECK(cudaMemcpy(a+b*(L-1),&x,8,cudaMemcpyHostToDevice));
    if(k&2)CHECK(cudaMemcpy(a+b*(L-4),&y,8,cudaMemcpyHostToDevice));
    for(int t=0;t<=T;t++){
       sample<<<1,20>>>(a,buf,t,L);
       if(t==T)break;
       int R=3+std::min(t+1,T-(t+1));
       step<<<dim3(R+1,2*R+1),256>>>(a,p,L,R);
       double* w=a;a=p;p=w;
    }
    CHECK(cudaGetLastError());CHECK(cudaMemcpy(out.data(),buf,out.size()*8,cudaMemcpyDeviceToHost));
    for(int t=0;t<=T;t++){
       printf("%d %d",k,t);
       for(int i=0;i<20;i++){double z=out[t*20+i];if(!std::isfinite(z))exit(2);printf(" %.17g",z);}
       puts("");
    }
    fflush(stdout);fprintf(stderr,"done %d\n",k);
 }
}
