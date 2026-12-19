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
   double gamma,K,H,f0,f1;
   Wave *wave;
};
__global__ void init(Run r,double *x,double *p){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.N)return;
   int row=blockIdx.y;
   int v[4]={row<4?1:row<8?-1:0,(row&2)?-1:1,(row&1)?-1:1,1};
   x+=row*r.N;p+=row*r.N;
   double X=0.,P=0.;
   for(int k=0;k<32;k++){
     Wave w=r.wave[32*row+k];
     double t=twopi*(((long long)i*w.k)%r.N)/r.N;
     double s,c;sincos(t,&s,&c);
     X+=(w.a*c-w.b*s);
     P+=(w.c*c-w.d*s);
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
__global__ void evolve(Run r,double f,const double *x,double *p,const double *F){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   x+=blockIdx.y*r.N*1;p+=blockIdx.y*r.N*1;F+=blockIdx.y*r.N*1;if(i>=r.N)return;
   p[i]=2*x[i]-p[i]+.04*(f*x[i]-L(r,x,i)+F[i]-L(r,F,i)/filterden);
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
    y+=2*blockIdx.y*r.N;E+=blockIdx.y*r.N;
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
    if(valid)E[i]=value;
}
void run(Run r,int horizon,long limit){
   int N=r.N,G=(N+63)/64;dim3 grid(G,12);
   r.K=k0/(r.n*r.n);r.H=1+k0-r.K;
   r.f0=r.on*(.2*log(84.79318771573914)-.8);
   r.f1=-r.f0/(1+.04*r.f0);
   double *x,*p,*s,*b,*F,*E;cd *y;
   for(auto a:{&x,&p,&s,&b,&F,&E}){CK(cudaMalloc(a,12*N*sizeof(double)));}
   CK(cudaMalloc(&y,24*N*sizeof(cd)));
   cufftHandle plan;CK(cufftPlan1d(&plan,N,CUFFT_Z2Z,24));
   std::vector<double> values(12*N),sv(12*N);
   std::vector<int> classes(N,5);
   classes[0]=0;
   for(int i=1;i<=8;i++)classes[i]=i==4?1:2;
   Wave buf[384];
   for(int i=0;i<384;i++){
      auto &w=buf[i];
      if(scanf("%d%lf%lf%lf%lf",&w.k,&w.a,&w.b,&w.c,&w.d)!=5)exit(4);
      classes[w.k]=3+(i%2);
   }
   CK(cudaMalloc(&r.wave,sizeof(buf)));
   CK(cudaMemcpy(r.wave,buf,sizeof(buf),cudaMemcpyHostToDevice));
   cudaStream_t stream;CK(cudaStreamCreate(&stream));
   CK(cufftSetStream(plan,stream));
   init<<<grid,64,0,stream>>>(r,x,p);
   CK(cudaStreamSynchronize(stream));
   auto cycle=[&](){
      for(int j=0;j<4;j++){
         smooth<<<grid,64,0,stream>>>(r,x,s,b);
         grad<<<grid,64,0,stream>>>(r,s,b,F);
         evolve<<<grid,64,0,stream>>>(r,(j==0||j==3)?r.f0:r.f1,x,p,F);
         std::swap(p,x);
      }
   };
   cudaGraph_t graph;
   cudaGraphExec_t exec;
   CK(cudaStreamBeginCapture(stream,cudaStreamCaptureModeThreadLocal));
   for(int j=0;j<32;j++)cycle();
   CK(cudaStreamEndCapture(stream,&graph));CK(cudaGraphInstantiate(&exec,graph,nullptr,nullptr,0));
   int periods=0;
   auto record=[&](){
      pack<<<grid,64,0,stream>>>(r,y,x,p);
      CK(cufftExecZ2Z(plan,y,y,CUFFT_FORWARD));
      score<<<grid,64,0,stream>>>(r,y,E);
      CK(cudaStreamSynchronize(stream));
      smooth<<<grid,64,0,stream>>>(r,x,s,b);
      CK(cudaStreamSynchronize(stream));
      CK(cudaMemcpy(values.data(),E,12*N*sizeof(double),cudaMemcpyDeviceToHost));
      CK(cudaMemcpy(sv.data(),s,12*N*sizeof(double),cudaMemcpyDeviceToHost));
      for(int j=0;j<12;j++){
         long double e[6]={},U=0.;
         auto v=&sv[j*N];
         double maxv=0.;
         for(int i=0;i<N;i++){
            int label=std::min(i,N-i);
            e[classes[label]]+=values[j*N+i];
            double a=v[i],z=a/r.n, d1=a-v[i+1<N?i+1:0],d5=a-v[i+5<N?i+5:i+5-N];
            double m1=a-v[i?i-1:N-1],m5=a-v[i>=5?i-5:i-5+N];
            double M=1.5*(r.K*(d1*d1+m1*m1)+r.H*(d5*d5+m5*m5));
            U+=-r.gamma*a/sqrt(1+a*a)*M+a*a*z*z*z*z/6;
            maxv=std::max(maxv,fabs(a));
         }
         cd Z,P;
         CK(cudaMemcpy(&Z,y+2*j*N+4,sizeof(Z),cudaMemcpyDeviceToHost));
         CK(cudaMemcpy(&P,y+(2*j+1)*N+4,sizeof(P),cudaMemcpyDeviceToHost));
         printf("%d %d %d",r.id,j,periods);
         for(auto a:e){
             if(!std::isfinite(a))exit(4);
             printf(" %.20Lg",a);
         }
         printf(" %.20Lg %.17g %.17g %.17g %.17g %.17g\n",r.n*r.n*U/N,Z.x/N,Z.y/N,P.x/N,P.y/N,maxv);
      }
      fflush(stdout);
   };
   record();
   std::vector<int> observe;
   for(int v=1;v<horizon;v*=2)observe.push_back(v);
   for(int j=1;j<=32;j++)observe.push_back((int)((long long)j*horizon/32));
   std::sort(observe.begin(),observe.end());
   for(int target:observe){
      if(periods==target)continue;
      while(periods+32<=target){
         CK(cudaGraphLaunch(exec,stream));periods+=32;
         if(periods%4096==0){CK(cudaStreamSynchronize(stream));if(time(nullptr)>=limit)exit(9);}
      }
      while(periods<target){cycle();periods++;}
      record();
   }
   CK(cudaGraphExecDestroy(exec));CK(cudaGraphDestroy(graph));CK(cudaStreamDestroy(stream));
   fflush(stdout);CK(cufftDestroy(plan));CK(cudaFree(y));CK(cudaFree(r.wave));
   for(auto a:{x,p,s,b,F,E}){CK(cudaFree(a));}
}
int main(int argc,char **argv){
  long limit=std::atol(argv[1]);int horizon;
  Run r;
  while(scanf("%d",&horizon)==1&&scanf("%d%d%d%lf",&r.id,&r.n,&r.N,&r.gamma)==4){
    if(time(nullptr)>=limit)exit(9);
    run(r,horizon,limit);
  }
}
