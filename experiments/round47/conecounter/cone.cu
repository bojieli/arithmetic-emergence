#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#define CHECK(x) do {cudaError_t z=(x);if(z!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(z));exit(1);}}while(0)
using ll=long long;
__global__ void step(const double* __restrict__ u,double* __restrict__ prev,int L,int R,int P){
 int w=(int)blockIdx.y-R,y=blockIdx.x,left=R-abs(w)-y;
 if(left<0)return;
 ll a=P*L,b=a*L,h=b*(w+(L-1))+a*y;
 for(int j=threadIdx.x;j<(left+1)*P;j+=blockDim.x){
   int x=j/P,r=j%P;
   ll i=h+j;
   int flip=(P-r)%P;
   double q=u[i],s=u[i+P]+u[x?i-P:i-r+P+flip];
   s+=u[i+a+(r+x)%P-r];
   int r1=(r+P-x%P)%P;
   s+=u[y?i-a+r1-r:i+a+(P-r1)%P-r];
   s+=u[i+b];s+=u[i-b];
   prev[i]=2*q-prev[i]+.04*(s+(-7+.1*log(fmax(q*q,1e-100)))*q);
 }
}
__global__ void sample(const double* u,double* buf,int t,int L,int P){
 int j=threadIdx.x,k=j/P,r=j%P;
 ll b=1LL*P*L*L;
 buf[4*P*t+j]=u[(L-1)*b+r+(k==0?0:k==1?3*P:k==2?3*P*L:3*b)];
}
int main(int argc,char**argv){
 const int P=atoi(argv[2]),T=atoi(argv[1]),L=T/2+5;
 ll b=1LL*P*L*L,N=b*(2*L-1);
 double *a,*p,*buf;
 size_t freeB,totalB;CHECK(cudaMemGetInfo(&freeB,&totalB));if(freeB<16*N+4ULL*1024*1024*1024)return 3;
 CHECK(cudaMalloc(&a,N*8));CHECK(cudaMalloc(&p,N*8));CHECK(cudaMalloc(&buf,4*P*(T+1)*8));
 std::vector<double> out(4*P*(T+1));
 fprintf(stderr,"T %d, %lld double fields per slice\n",T,N);
 for(int k=1;k<=3;k++){
    CHECK(cudaMemset(a,0,N*8));CHECK(cudaMemset(p,0,N*8));double x=1,y=.1;
    if(k&1)CHECK(cudaMemcpy(a+b*(L-1),&x,8,cudaMemcpyHostToDevice));
    if(k&2)CHECK(cudaMemcpy(a+b*(L-4),&y,8,cudaMemcpyHostToDevice));
    for(int t=0;t<=T;t++){
       sample<<<1,4*P>>>(a,buf,t,L,P);
       if(t==T)break;
       int R=3+std::min(t+1,T-(t+1));
       step<<<dim3(R+1,2*R+1),256>>>(a,p,L,R,P);
       double* w=a;a=p;p=w;
    }
    CHECK(cudaGetLastError());CHECK(cudaMemcpy(out.data(),buf,out.size()*8,cudaMemcpyDeviceToHost));
    for(int t=0;t<=T;t++){
       printf("%d %d %d",P,k,t);
       for(int i=0;i<4*P;i++){double z=out[t*4*P+i];if(!std::isfinite(z))exit(2);printf(" %.17g",z);}
       puts("");
    }
    fflush(stdout);fprintf(stderr,"done %d\n",k);
 }
}
