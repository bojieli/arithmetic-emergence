#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <random>
#include <cuda_runtime.h>
#define CK(call) do{auto e=(call);if(e!=cudaSuccess){fprintf(stderr,"line %d %s\n",__LINE__,cudaGetErrorString(e));exit(2);}}while(0)
constexpr int N=4000,M=125,R=32;
__constant__ int ids[M*4];
__global__ void step(const double *a,double*b,const double*d,int j,int lin){
 int i=threadIdx.x+blockIdx.x*blockDim.x,q=blockIdx.y;
 if(i>=N)return;
 int k=(blockIdx.z*M+q)*N+i;
 double u=a[k],f=4*u*(lin?2:2+u);
 for(int t=0;t<4;t++){
    double w=a[(blockIdx.z*M+ids[4*q+t])*N+i];
    f-=w*(lin?2:2+w);
 }
 int s=q*M;
 double acc=(d[s+i%M]*(a[k+(i==N-1?1-N:1)]-u)+d[s+(i+M-1)%M]*(a[k+(i?-1:N-1)]-u))*2500.-(lin?1:1+u)*f/16;
 b[k]=j?2*u-b[k]+.0001*acc:u+.01*b[k]+.00005*acc;
}
__global__ void sample(const double*a,double*out,int t,int off){
 int i=threadIdx.x,q=blockIdx.y,r=blockIdx.x;
 for(int k=0;k<3;k++){
    out[(((t*R+r)*3+k)*M+q)]=a[(r*M+q)*N+N/2+off+k-1];
 }
}
// Local smooth random waves through deterministic Fourier data per channel and trial.
__global__ void init(double*a,double*b,const double*coef){
 int i=threadIdx.x+blockIdx.x*blockDim.x,q=blockIdx.y;
 if(i>=N)return;
 int k=(blockIdx.z*M+q)*N+i;
 double x=0,v=0;
 for(int l=0;l<6;l++){
    const double* p=coef+((blockIdx.z*M+q)*6+l)*5;
    double c,s;sincos((2*3.141592653589793/N)*p[0]*i,&s,&c);
    x+=c*p[1]+s*p[2];v+=c*p[3]+s*p[4];
 }
 a[k]=x;b[k]=v;
}
int main(int argc,char**argv){
 int lin=atoi(argv[1]),seed=atoi(argv[2]),off=atoi(argv[3]);
 std::mt19937_64 rng(seed);
 std::normal_distribution<double> normal;
 std::uniform_int_distribution<int> mode(10,110);
 int id[4*M];double D[M*M];
 if(fread(id,sizeof(id),1,stdin)!=1||fread(D,sizeof(D),1,stdin)!=1)return 2;
 CK(cudaMemcpyToSymbol(ids,id,sizeof(id)));
 double *a,*b,*d,*z,*p;
 size_t size=N*M*R*8L;
 CK(cudaMalloc(&a,size));CK(cudaMalloc(&b,size));CK(cudaMalloc(&d,sizeof(D)));
 CK(cudaMemcpy(d,D,sizeof(D),cudaMemcpyHostToDevice));
 std::vector<double>coef(R*M*6*5),out(5*R*M*3);
 CK(cudaMalloc(&z,out.size()*8));CK(cudaMalloc(&p,coef.size()*8));
 dim3 grid((N+255)/256,M,R);
 for(int rep=0;rep<10;rep++){
   for(int i=0;i<coef.size();i+=5){
    coef[i]=mode(rng);
    for(int h=1;h<5;h++)coef[i+h]=normal(rng)*(h<3?.04:.16);
   }
   CK(cudaMemcpy(p,coef.data(),coef.size()*8,cudaMemcpyHostToDevice));
   init<<<grid,256>>>(a,b,p);
   for(int j=0;j<=36;j++){
    if(j>=28 && (j==28||j==31||j==32||j==33||j==36))
      sample<<<dim3(R,M),1>>>(a,z,j==28?0:j==36?4:j-30,off);
    if(j<36){step<<<grid,256>>>(a,b,d,j,lin);std::swap(a,b);}
   }
   CK(cudaGetLastError());CK(cudaMemcpy(out.data(),z,out.size()*8,cudaMemcpyDeviceToHost));
   if(fwrite(out.data(),out.size()*8,1,stdout)!=1)return 3;
 }
}
