#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
#include <numeric>
#include <algorithm>
using namespace std;
#define CHECK(x) do{cudaError_t z=(x);if(z!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(z));exit(1);}}while(0)
__constant__ double shape[25];
__constant__ double rates[6];
const int BS=256;
__device__ double reduce(double x){
    __shared__ double buf[8];
    int lane=threadIdx.x%32,warp=threadIdx.x/32;
    for(int d=16;d>0;d/=2)x+=__shfl_down_sync(0xffffffff,x,d);
    if(!lane)buf[warp]=x;
    __syncthreads();
    x=threadIdx.x<8?buf[lane]:0.;
    __syncthreads();
    if(!warp)for(int d=4;d>0;d/=2)x+=__shfl_down_sync(0xffffffff,x,d);
    return x;
}
__global__ void init(double *u,double *p,const unsigned char *flag,int m,int N,bool kick){
    int i=blockDim.x*blockIdx.x+threadIdx.x;if(i>=N)return;
    int z=i/m%5,x=i/(m*5*m);
    u[i]=flag[i]?(kick?.65:2.):.5; p[i]=kick?.5:u[i];
    for(int j=0;j<6;j++){
        double s=j<2?1.:j<4?shape[x%5*5+z]:x%2?-1.:1.;
        u[i+(j+1)*N]=(j%2?0:s);
        p[i+(j+1)*N]=rates[j]*s;
    }
}
__global__ void step(const double* __restrict__ u,double* __restrict__ p,double* part,int m,int N){
    int i=blockDim.x*blockIdx.x+threadIdx.x;
    int w=i%m,z=i/m%5,y=i/(m*5)%m,x=i/(m*5*m),dx=m*5*m,dy=m*5;
    int xm=x?-dx:N-dx,xp=x==m-1?dx-N:dx;
    int ym=(y?-dy:dx-dy)+((z+m-x)%5-z)*m,yp=(y==m-1?dy-dx:dy)+((z+x)%5-z)*m;
    int wm=w?-1:m-1,wp=w==m-1?1-m:1;
    double obs[10]={};
    if(i<N){
        double lg=log(u[i]*u[i]);obs[0]=.8-.1*lg;
        #pragma unroll
        for(int c=0;c<7;c++){
            int j=c*N+i;
            double a=u[j+xm]+u[j+xp]+u[j+ym]+u[j+yp]+u[j+wm]+u[j+wp];
            double v=2*u[j]-p[j]+.04*(c?a-(6+obs[0])*u[j]:a-7*u[j]+.1*u[j]*lg);
            p[j]=v;
            if(c){
                int k=(c-1)/2;
                double s=k==0?1.:k==1?shape[x%5*5+z]:x%2?-1.:1.;
                obs[1+3*k+(c-1)%2]=v*s;obs[3+3*k]+=v*v;
            }
        }
    }
    for(int k=0;k<10;k++){
        double z=reduce(obs[k]);
        if(!threadIdx.x)part[gridDim.x*k+blockIdx.x]=z;
    }
}
__global__ void finish(double *part,int n,double *result){
    double x=0.;for(int i=threadIdx.x;i<n;i+=BS)x+=part[blockIdx.x*n+i];
    x=reduce(x);
    if(!threadIdx.x)result[blockIdx.x]=x;
}
void test(int m,int count,int seed,int T){
    int N=5*m*m*m,blocks=(N+BS-1)/BS;
    size_t freeB,totalB;CHECK(cudaMemGetInfo(&freeB,&totalB));
    if(120ULL*N>freeB){fprintf(stderr,"skip %d due to free memory\n",m);return;}
    vector<unsigned char> flag(N);
    // Seeds 100+ use exact rejection sampling. 200+ excite whole fibers,
    // 300+ excite blocks of 2x2x2x5. The same low two digits select replicate.
    int grouping=seed/100;if(grouping>3)grouping-=3;
    int side=grouping==3?2:1;
    int g=grouping>=2?5*side*side*side:1, cells=N/g;
    vector<int> order(cells);iota(order.begin(),order.end(),0);
    mt19937 rng(seed%100);
    for(int i=0;i<count/g;i++){
        unsigned n=cells-i,r=rng();
        if(grouping)while(r<(-n)%n)r=rng();
        int j=i+r%n;swap(order[i],order[j]);
        if(g==1)flag[order[i]]=1;
        else{
            int b=m/side,k=order[i];
            for(int x=side*(k/b/b);x<side*(1+k/b/b);x++)
            for(int y=side*(k/b%b);y<side*(1+k/b%b);y++)
            for(int z=0;z<5;z++)
            for(int w=side*(k%b);w<side*(1+k%b);w++)flag[((x*m+y)*5+z)*m+w]=1;
        }
    }
    unsigned char *mask;
    double *u,*p,*part,*out;
    CHECK(cudaMalloc(&mask,N)); CHECK(cudaMemcpy(mask,flag.data(),N,cudaMemcpyHostToDevice));
    CHECK(cudaMalloc(&u,56ULL*N));CHECK(cudaMalloc(&p,56ULL*N));
    CHECK(cudaMalloc(&part,80ULL*blocks)); CHECK(cudaMalloc(&out,80ULL*T));
    init<<<blocks,BS>>>(u,p,mask,m,N,seed>=400);
    for(int t=0;t<T;t++){
        step<<<blocks,BS>>>(u,p,part,m,N);
        finish<<<10,BS>>>(part,blocks,out+10*t);swap(u,p);
    }
    CHECK(cudaGetLastError());vector<double> res(10*T);
    CHECK(cudaMemcpy(res.data(),out,80ULL*T,cudaMemcpyDeviceToHost));
    for(int t=0;t<T;t++){
        printf("%d %d %d %d",m,count,seed,t+1);
        for(int k=0;k<10;k++){
            double x=res[t*10+k]/N;if(!isfinite(x))exit(2);printf(" %.17g",x);
        }
        puts("");
    }
    fflush(stdout);
    CHECK(cudaFree(mask));CHECK(cudaFree(u));CHECK(cudaFree(p));CHECK(cudaFree(part));CHECK(cudaFree(out));
    fprintf(stderr,"Finished L=%d count=%d seed=%d T=%d\n",m,count,seed,T);
}
int main(int argc,char** argv){
    int devices;CHECK(cudaGetDeviceCount(&devices));if(devices!=1)return 4;
    cudaDeviceProp gpu;CHECK(cudaGetDeviceProperties(&gpu,0));fprintf(stderr,"device %s\n",gpu.name);
    double f[5]={1,1,1,1,1},s[25],r[6],k[3]={0.,1.0335520108566278,4.};
    for(int t=0;t<150;t++){
        double g[5];for(int i=0;i<5;i++)g[i]=f[(i+1)%5]+f[(i+4)%5]+(4+2*cos(2*M_PI*i/5))*f[i];
        for(int i=0;i<5;i++)f[i]=g[i]/g[0];
    }
    double norm=0;for(int i=0;i<25;i++){s[i]=f[i/5]*sin(2*M_PI*(i%5)/5);norm+=s[i]*s[i];}
    for(double &x:s)x/=sqrt(norm/25);
    for(int j=0;j<3;j++){double a=-2*asin(.1*sqrt(.8-.1*log(.25)+k[j]));r[2*j]=cos(a);r[2*j+1]=sin(a);}
    CHECK(cudaMemcpyToSymbol(shape,s,sizeof s)); CHECK(cudaMemcpyToSymbol(rates,r,sizeof r));
    if(argc==5){test(atoi(argv[1]),atoi(argv[2]),atoi(argv[3]),atoi(argv[4]));return 0;}
    for(int m:{10,40,80,160,240,320}){
        int n=5*m*m*m;
        for(int seed=1;seed<=4;seed++)test(m,n/10,seed,96);
        if(m>=80)test(m,500,1,96);
    }
}
