#include <algorithm>
#include <ctime>
#include <cuda_runtime.h>
#include <cufft.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#define CK(x) do{if((x)!=0){fprintf(stderr,"line %d error\n",__LINE__);exit(2);}}while(0)
using cd=double2;
constexpr double k0=.20890894205034952, filterden=12*(1+k0), twopi=6.283185307179586476925286766559;
struct Wave{int k,i,j;double a,b,c,d;};
struct Run{
   int id,n,N,d=3,on=1,blend=0;
   double gamma,K,H,f0,f1,keep;
   Wave wave[7]; double ratio[12][4];
};
__global__ void init(Run r,double *x,double *p){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.N)return;
   int row=blockIdx.y;
   double a=r.ratio[row][0],u=r.ratio[row][1];
   double v[4]={a,u,u,1};
   x+=row*r.N;p+=row*r.N;
   double X=0.,P=0.;
   for(int k=0;k<7;k++){
     Wave w=r.wave[k];
     double t=twopi*(((long long)i*w.k)%r.N)/r.N;
     double s,c;sincos(t,&s,&c);if(k==2){
        double z=c;c=c*r.ratio[row][2]-s*r.ratio[row][3];s=s*r.ratio[row][2]+z*r.ratio[row][3];
     }
     X+=v[w.i]*v[w.j]*(w.a*c-w.b*s);
     P+=v[w.i]*v[w.j]*(w.c*c-w.d*s);
   }
   x[i]=2*X;p[i]=2*P;
}
__device__ double l(const double *x,int i,int j,int N){
   return (x[i]-x[i+j<N?i+j:i+j-N])+(x[i]-x[i>=j?i-j:i-j+N]);
}
__device__ double L(Run r,const double *x,int i){
   return r.d*(r.K*l(x,i,1,r.N)+r.H*l(x,i,5,r.N));
}
__global__ void smooth(Run r,const double *x,double *s,double *b){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   x+=blockIdx.y*r.N*1;s+=blockIdx.y*r.N*1;b+=blockIdx.y*r.N*1;if(i>=r.N)return;
   double v=x[i]-L(r,x,i)/filterden;
   s[i]=v;b[i]=v/sqrt(1+v*v);
}
__global__ void grad(Run r,const double *s,const double *b,double *F){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   s+=blockIdx.y*r.N*1;b+=blockIdx.y*r.N*1;F+=blockIdx.y*r.N*1;if(i>=r.N)return;
   double v=s[i],z=b[i],M=0.,B=0.;
   for(int a=0;a<2;a++){
      int j=a?(r.blend?4:5):1;
      double w=r.d*(r.blend?(a?.2:.8)*r.K:(a?r.H:r.K));
      for(int t=-1;t<=1;t+=2){
         int k=i+t*j;if(k<0)k+=r.N;if(k>=r.N)k-=r.N;
         double e=v-s[k];M+=.5*w*e*e;B+=w*(z+b[k])*e;
      }
   }
   double f=1/sqrt(1+v*v), y=v/r.n;
   F[i]=r.gamma*(M*f*f*f+B)-v*y*y*y*y;
}
__global__ void reduceMean(Run r,const double *input,double *out,int length,bool final){
    int j=blockIdx.x*blockDim.x+threadIdx.x;
    int row=blockIdx.y;
    const double *v=input+row*length;
    double a=j<length?v[j]:0.;
    for(int d=16;d>=1;d/=2)a+=__shfl_down_sync(0xffffffff,a,d);
    __shared__ double warp[8];
    int t=threadIdx.x;
    if(t%32==0)warp[t/32]=a;
    __syncthreads();
    if(t<32){
        double sum=t<8?warp[t]:0.;
        for(int d=16;d>=1;d/=2)sum+=__shfl_down_sync(0xffffffff,sum,d);
        if(t==0)out[row*gridDim.x+blockIdx.x]=final?(1.-r.keep)*sum/r.N:sum;
    }
}
__global__ void evolve(Run r,const double*mean,double f,const double *x,double *p,const double *F){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   x+=blockIdx.y*r.N*1;p+=blockIdx.y*r.N*1;F+=blockIdx.y*r.N*1;if(i>=r.N)return;
   p[i]=2*x[i]-p[i]+.04*(f*x[i]-L(r,x,i)+F[i]-L(r,F,i)/filterden-mean[blockIdx.y]);
}
__global__ void pack(Run r,cd *y,const double *x,const double *p){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   x+=blockIdx.y*r.N*1;p+=blockIdx.y*r.N*1;y+=blockIdx.y*r.N*2;if(i>=r.N)return;
   y[i]={x[i],0.};y[i+r.N]={p[i],0.};
}
__device__ double square(double x){return x*x;}
__global__ void score(Run r,const cd *y,double *E){
    int i=threadIdx.x+blockIdx.x*blockDim.x;
    bool valid=i<r.N;if(!valid)i=r.N-1;
    y+=2*blockIdx.y*r.N;E+=blockIdx.y*(gridDim.x+1);
    cd X=y[i],P=y[i+r.N];
    double q=twopi*i/r.N;
    double l=4*r.d*(r.K*square(sin(.5*q))+r.H*square(sin(2.5*q)));
    double a=1.,b=0.,c=0.,d=1.;
    for(int t=0;t<4;t++){
        double f=(t==0||t==3)?r.f0:r.f1;
        double u=2+.04*(f-l);
        double e=u*a-c,g=u*b-d;c=a;d=b;a=e;b=g;
    }
    double co=.5*(a+d),sn2=(1-co)*(1+co),h=.2/r.n;
    double ratio=i?acos(co)/sqrt(sn2):1.;
    double slope=i?(d-a)/(2*b):1.;
    double value=square(P.x-slope*X.x)+square(P.y-slope*X.y);
    if(i)value+=sn2/(b*b)*(X.x*X.x+X.y*X.y);
    value*=(-b)*ratio/(8*h*h*r.N*r.N);
    if(i==0) E[gridDim.x]=value;
    __shared__ double v[64];
    int t=threadIdx.x;v[t]=valid?value:0.;__syncthreads();
    for(int j=32;j;j/=2){if(t<j)v[t]+=v[t+j];__syncthreads();}
    if(!t)E[blockIdx.x]=v[0];
}
__global__ void traces(Run r,const cd *y,cd *out){
   int row=blockIdx.x;
   int t=threadIdx.x;
   int j=t/2;
   int i=j==3?2*r.wave[0].k:(r.wave[j].k+r.N)%r.N;
   out[8*row+t]=y[(2*row+t%2)*r.N+i];
}
void run(Run r,int horizon,long limit){
   int N=r.N,G=(N+63)/64,blocks=(N+255)/256;if(blocks>256)exit(4);dim3 grid(G,12);
   r.K=k0/(r.n*r.n);r.H=1+k0-r.K;
   r.f0=r.on*(.2*log(84.79318771573914)-.8);
   r.f1=-r.f0/(1+.04*r.f0);
   double *x,*p,*s,*b,*F,*E,*partial,*mean;cd *y;
   for(auto a:{&x,&p,&s,&b,&F,&E}){CK(cudaMalloc(a,12*N*sizeof(double)));}
   CK(cudaMalloc(&partial,12*blocks*sizeof(double)));CK(cudaMalloc(&mean,12*sizeof(double)));
   CK(cudaMalloc(&y,24*N*sizeof(cd)));
   cufftHandle plan;CK(cufftPlan1d(&plan,N,CUFFT_Z2Z,24));
   std::vector<double> values(12*(G+1));
   cudaStream_t stream;CK(cudaStreamCreate(&stream));
   CK(cufftSetStream(plan,stream));
   init<<<grid,64,0,stream>>>(r,x,p);
   CK(cudaStreamSynchronize(stream));
   auto cycle=[&](){
      for(int j=0;j<4;j++){
         smooth<<<grid,64,0,stream>>>(r,x,s,b);
         grad<<<grid,64,0,stream>>>(r,s,b,F);
         reduceMean<<<dim3(blocks,12),256,0,stream>>>(r,F,partial,N,false);
         reduceMean<<<dim3(1,12),256,0,stream>>>(r,partial,mean,blocks,true);
         evolve<<<grid,64,0,stream>>>(r,mean,(j==0||j==3)?r.f0:r.f1,x,p,F);
         std::swap(p,x);
      }
   };
   cudaGraph_t graph;
   cudaGraphExec_t exec;
   CK(cudaStreamBeginCapture(stream,cudaStreamCaptureModeThreadLocal));
   for(int j=0;j<32;j++)cycle();
   CK(cudaStreamEndCapture(stream,&graph));CK(cudaGraphInstantiate(&exec,graph,nullptr,nullptr,0));
   cd *spec;
   CK(cudaMalloc(&spec,96*sizeof(cd)));
   std::vector<cd> series(96);
   int periods=0,checked=0;
   auto record=[&](){
      pack<<<grid,64,0,stream>>>(r,y,x,p);
      CK(cufftExecZ2Z(plan,y,y,CUFFT_FORWARD));
      traces<<<12,8,0,stream>>>(r,y,spec);
      if(!periods){
         score<<<grid,64,0,stream>>>(r,y,E);
         smooth<<<grid,64,0,stream>>>(r,x,s,b);
      }
      CK(cudaStreamSynchronize(stream));
      CK(cudaMemcpy(series.data(),spec,96*sizeof(cd),cudaMemcpyDeviceToHost));
      std::vector<double> initial;
      if(!periods){
         CK(cudaMemcpy(values.data(),E,12*(G+1)*sizeof(double),cudaMemcpyDeviceToHost));
         initial.resize(12*N);
         CK(cudaMemcpy(initial.data(),s,12*N*sizeof(double),cudaMemcpyDeviceToHost));
      }
      for(int row=0;row<12;row++){
          printf("%d %d %d",r.id,row,periods);
          for(int j=0;j<8;j++){
             cd u=series[row*8+j];
             if(!std::isfinite(u.x+u.y))exit(4);
             printf(" %.17g %.17g",u.x/N,u.y/N);
          }
          if(!periods){
              long double Q=0.,U=0.;
              for(int j=0;j<G;j++)Q+=values[row*(G+1)+j];
              for(int j=0;j<N;j++){
                 long double v=initial[row*N+j],M=0.;
                 for(int k:{-5,-1,1,5}){
                     long double d=v-initial[row*N+(j+k+N)%N];
                     M+=1.5L*(abs(k)==5?r.H:r.K)*d*d;
                 }
                 U+=-r.gamma*v/sqrtl(1+v*v)*M+powl(v,6)/(6*powl(r.n,4));
              }
              printf(" %.20Lg %.20Lg",Q,U/N);
          }
          printf("\n");
      }
      fflush(stdout);
   };
   record();
   std::vector<int> observe;
   for(int v=1;v<horizon;v*=2)observe.push_back(v);
   for(int j=1;j<=32;j++)observe.push_back((int)((long long)j*horizon/32));
   observe.clear();
   for(int j=1630863;j<=1631063;j++)observe.push_back(j);
   for(int j=1654463;j<=1654663;j++)observe.push_back(j);
   for(int j=1640063;j<=1640263;j++)observe.push_back(j);
   for(int j=1645463;j<=1645663;j++)observe.push_back(j);
   for(int j=1641663;j<=1641863;j++)observe.push_back(j);
   for(int j=1643863;j<=1644063;j++)observe.push_back(j);
   std::sort(observe.begin(),observe.end());
   for(int target:observe){
      if(periods==target)continue;
      while(periods+32<=target){
         CK(cudaGraphLaunch(exec,stream));periods+=32;
         if(periods-checked>=4096){checked=periods;CK(cudaStreamSynchronize(stream));if(time(nullptr)>=limit)exit(9);}
      }
      while(periods<target){cycle();periods++;}
      record();
   }
   CK(cudaGraphExecDestroy(exec));CK(cudaGraphDestroy(graph));CK(cudaStreamDestroy(stream));
   fflush(stdout);CK(cufftDestroy(plan));CK(cudaFree(y));CK(cudaFree(spec));CK(cudaFree(partial));CK(cudaFree(mean));
   for(auto a:{x,p,s,b,F,E}){CK(cudaFree(a));}
}
int main(int argc,char **argv){
  long limit=std::atol(argv[1]);int horizon;
  Run r;
  while(scanf("%d",&horizon)==1&&scanf("%d%d%d%lf%lf",&r.id,&r.n,&r.N,&r.gamma,&r.keep)==5){
    for(auto &v:r.wave)if(scanf("%d%d%d%lf%lf%lf%lf",&v.k,&v.i,&v.j,&v.a,&v.b,&v.c,&v.d)!=7)exit(4);
    for(auto &a:r.ratio)for(auto &v:a)if(scanf("%lf",&v)!=1)exit(4);
    run(r,horizon,limit);
  }
}
