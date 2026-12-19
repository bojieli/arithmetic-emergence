#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
#define CK(expr) do{cudaError_t err=(expr);if(err!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(err));exit(1);}}while(0)
struct Grid{int D,L,W,N;double h,H,dt,cut;};
struct Sample{double s[6];};
__device__ int fold(int i,int L){return i<0?-i:(i>=L?2*(L-1)-i:i);}
__device__ int wrap(int i,int W){return i<0?W+i:(i>=W?i-W:i);}
__global__ void init(Grid g,double *u,double *p,int d,double left,double right){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=g.N)return;
 int x=i%g.L,y=i/g.L%g.L,z=i/(g.L*g.L)-g.W/2;
 int b=z-d*g.D;if(b<-g.W/2)b+=g.W;
 double r1=(x*x+y*y+z*z)*g.h*g.h,r2=(x*x+y*y+b*b)*g.h*g.h;
 double c=g.cut*g.cut+1.e-12;
 u[i]=p[i]=(r1<=c?left*exp(-r1*.05):0.)+(r2<=c?right*exp(-r2*.05):0.);
}
__global__ void step(Grid g,double *u,double *p){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=g.N)return;
 int L=g.L,x=i%L,y=i/L%L,z=i/(L*L);
 double a=u[i],lap=0;
 #pragma unroll
 for(int r=0;r<2;r++){
    int h=r?1:5;
    double l=u[i+fold(x-h,L)-x]+u[i+fold(x+h,L)-x]-2*a;
    l+=u[i+L*(fold(y-h,L)-y)]+u[i+L*(fold(y+h,L)-y)]-2*a;
    l+=u[i+L*L*(wrap(z-h,g.W)-z)]+u[i+L*L*(wrap(z+h,g.W)-z)]-2*a;
    lap+=(r?.25:1/(g.H*g.H))*l;
 }
 p[i]=2*a-p[i]+g.dt*g.dt*(lap-a+(a?.2*a*log(fabs(a)):0.));
}
__global__ void sample(Grid g,const double *u,const double *p,Sample *out){
 __shared__ Sample buf[256];
 int t=threadIdx.x,i=blockIdx.x*blockDim.x+t,n=8*g.D+1;
 int x=i%n,y=i/n%n,w=i/(n*n)-(n-1),l=g.L*g.L;
 double r=(x*x+y*y+w*w)*g.h*g.h;
 Sample q={};
 if(r<=64+1.e-12){
    int j=x+y*g.L+(w+g.W/2)*l;
    double a=u[j],b=p[j],v=(a-b)/g.dt,scale=5*g.h*g.h*g.h*(x?2:1)*(y?2:1);
    double e=scale*(a*a+v*v);
    double momentum=scale*b*(u[j+l]-u[j-l])/(2*g.h*g.dt);
    for(int k=0;k<2;k++)if(!k||r<=25+1.e-12){q.s[3*k]=e;q.s[3*k+1]=e*w*g.h;q.s[3*k+2]=momentum;}
 }
 buf[t]=q;__syncthreads();
 for(int k=128;k>0;k/=2){
    if(t<k)for(int j=0;j<6;j++)buf[t].s[j]+=buf[t+k].s[j];
    __syncthreads();
 }
 if(!t)out[blockIdx.x]=buf[0];
}
void experiment(int width,int length,int D,int cut,vector<int> dists){
 int L=width*D/2+1,W=length*D,N=L*L*W,n=8*D+1;
 Grid g={D,L,W,N,1./D,5./D,1./D,double(cut)};
 int B=(N+255)/256,A=(n*n*(2*n-1)+255)/256;
 double *u,*p;Sample *out;
 CK(cudaMalloc(&u,8ULL*N));CK(cudaMalloc(&p,8ULL*N));CK(cudaMalloc(&out,81ULL*A*sizeof(Sample)));
 vector<Sample> raw(A*81);
 for(int d:dists)for(int type=0;type<4;type++){
   if(!type && d!=dists[0])continue;
   init<<<B,256>>>(g,u,p,d,type==1?0.:1.,type==0?0.:(type==3?-1.:1.));
   for(int t=0;t<=80*D;t++){
      if(!(t%D))sample<<<A,256>>>(g,u,p,out+A*(t/D));
      if(t<80*D){step<<<B,256>>>(g,u,p);swap(p,u);}
   }
   CK(cudaGetLastError());CK(cudaMemcpy(raw.data(),out,raw.size()*sizeof(Sample),cudaMemcpyDeviceToHost));
   for(int t=0;t<=80;t++){
      printf("%d %d %d %d %d %d %d",width,length,D,cut,d,type,t);
      for(int k=0;k<6;k++){
         long double s=0;for(int j=0;j<A;j++)s+=raw[t*A+j].s[k];
         if(!isfinite((double)s))exit(3);
         printf(" %.17g",(double)s);
      }
      puts("");
   }
   fflush(stdout);
   fprintf(stderr,"Done %d %d D%d cut%d d%d type%d\n",width,length,D,cut,d,type);
 }
 CK(cudaFree(u));CK(cudaFree(p));CK(cudaFree(out));
}
int main(int argc,char**argv){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 4;
 if(argc==1)experiment(48,160,5,8,{20,26,32,40,50,60});
 else if(atoi(argv[1])==1){experiment(48,160,5,9,{20,26,32,40,50,60});experiment(64,200,5,8,{20,26,32,40,50,60});}
 else experiment(48,160,10,8,{20,32,60});
}
