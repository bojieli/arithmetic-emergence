#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#define CHECK(q) do{cudaError_t err=(q);if(err!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(err));exit(1);}}while(0)
__constant__ int ids[625];
__constant__ double shape[750];
__device__ double sum(double v){
 for(int i=16;i;i>>=1)v+=__shfl_down_sync(0xffffffff,v,i);
 __shared__ double s[4];
 if(threadIdx.x%32==0)s[threadIdx.x/32]=v;
 __syncthreads();
 return s[0]+s[1]+s[2]+s[3];
}
__global__ void step(const double*a,double*b,int n,double h,double dt,int it,double*o,int stride,int pair){
 int p=blockIdx.x,j=blockIdx.y,i=threadIdx.x;
 int k=125*(p+j*n),c=k+i;
 double u=i<125?a[c]:0;
 double l=0;
 if(i<125){
 auto val=[&](int d){return a[125*((p+n+d)%n+j*n)+i];};
 l=(16*(val(1)+val(-1))-30*u-val(2)-val(-2))/(12*h*h);
 }
 double mean=sum(l)/125;
 if(i<125){
 double f=4*u*(2+u);
 for(int q=1;q<=4;q++){double w=a[k+ids[i*5+q]];f-=w*(2+w);}
 double g=.49*l+(j==4?0.:.51*mean)-(1+u)*f/16;
 b[c]=it?2*u-b[c]+dt*dt*g:u+.5*dt*dt*g;
 }
 if(it%stride==0&&abs(p-3*n/4)==int(2/h+.5)){
 __syncthreads();
 double v=sum(i<125?u*shape[250*pair+125+i]:0)/125;
 if(i==0)o[(it/stride)*10+2*j+(p>3*n/4)]=v;
 }
}
int main(int argc,char**argv){
 int D=atoi(argv[1]),pair=atoi(argv[3]);double h=atof(argv[2]),dt=h/4;
 int n=lround(4*D/h),nt=lround((D+20)/dt),stride=lround(.1/dt);
 std::vector<double>x(n*625),s((nt/stride+1)*10);
 int idx[625];double v[750];FILE*f=fopen("init.bin","rb");if(!f||fread(idx,4,625,f)!=625||fread(v,8,750,f)!=750)return 1;
 CHECK(cudaMemcpyToSymbol(ids,idx,sizeof(idx)));CHECK(cudaMemcpyToSymbol(shape,v,sizeof(v)));
 for(int j=0;j<5;j++)for(int p=0;p<n;p++)for(int i=0;i<125;i++){
 auto bump=[&](double t){return fabs(t*h)>=4?0.:pow(1-t*h*t*h/16,6);};
 double src=(j==2?0:j==1?-1:1)*.03,rec=j==3?0:.03;
 x[(j*n+p)*125+i]=src*v[pair*250+i]*bump(p-n/2)+rec*v[pair*250+125+i]*bump(p-3*n/4-.001/h);}
 double*a,*b,*o;CHECK(cudaMalloc(&a,x.size()*8));CHECK(cudaMalloc(&b,x.size()*8));CHECK(cudaMalloc(&o,s.size()*8));CHECK(cudaMemcpy(a,x.data(),x.size()*8,cudaMemcpyHostToDevice));
 for(int it=0;it<=nt;it++){step<<<dim3(n,5),128>>>(a,b,n,h,dt,it,o,stride,pair);std::swap(a,b);}
 CHECK(cudaMemcpy(s.data(),o,s.size()*8,cudaMemcpyDeviceToHost));
 for(int t=0;t<=nt/stride;t++){printf("%.1f",.1*t);for(int j=0;j<10;j++)printf(" %.16g",s[t*10+j]);puts("");}
}
