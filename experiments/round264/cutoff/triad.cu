#include <cuda_runtime.h>
#include <cufft.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#define CK(x) do{if((x)!=0){fprintf(stderr,"line %d error\n",__LINE__);exit(2);}}while(0)
using cd=double2;
constexpr double k0=.20890894205034952, filterden=12*(1+k0), twopi=6.283185307179586476925286766559;
struct Run{
   int id,n,N,blend,P,I[3],d=3,on=1;
   double gamma,phi,A[3],z[6],K,H,f0,f1;
};
__global__ void init(Run r,double *x,double *p,double sign){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.N)return;
   double u=0,v=0;
   for(int j=0;j<3;j++){
     double t=twopi*(((long long)i*r.I[j])%r.N)/r.N+(j==2?r.phi:0.);
     double s,c;sincos(t,&s,&c);
     u+=r.A[j]*c;v+=r.A[j]*(r.z[2*j]*c-r.z[2*j+1]*s);
   }
   x[i]=2*sign*u;p[i]=2*sign*v;
}
__device__ double l(const double *x,int i,int j,int N){
   return (x[i]-x[i+j<N?i+j:i+j-N])+(x[i]-x[i>=j?i-j:i-j+N]);
}
__device__ double L(Run r,const double *x,int i){
   return r.d*(r.K*l(x,i,1,r.N)+r.H*l(x,i,5,r.N));
}
__global__ void smooth(Run r,const double *x,double *s,double *b){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.N)return;
   double v=x[i]-L(r,x,i)/filterden;
   s[i]=v;b[i]=v/sqrt(1+v*v);
}
__global__ void grad(Run r,const double *s,const double *b,double *F){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.N)return;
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
   if(i>=r.N)return;
   p[i]=2*x[i]-p[i]+.04*(f*x[i]-L(r,x,i)+F[i]-L(r,F,i)/filterden);
}
__global__ void pack(Run r,cd *y,const double *x,const double *p){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.N)return;
   y[i]={x[i],0.};y[i+r.N]={p[i],0.};
}
__device__ double square(double x){return x*x;}
__global__ void score(Run r,const cd *y,double *E){
    int i=threadIdx.x+blockIdx.x*blockDim.x;
    if(i>=r.N)return;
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
    for(int j=0;j<3;j++){
       int t=abs(r.I[j]);
       if(i==t)E[gridDim.x+1+2*j]=value;
       if(i==r.N-t)E[gridDim.x+2+2*j]=value;
    }
    __shared__ double v[64];
    int t=threadIdx.x;v[t]=value;__syncthreads();
    for(int j=32;j;j/=2){if(t<j)v[t]+=v[t+j];__syncthreads();}
    if(!t)E[blockIdx.x]=v[0];
}
void run(Run r){
   int N=r.N,G=N/64;
   if(N%64)exit(3);
   r.K=k0/(r.n*r.n);r.H=1+k0-r.K;
   r.f0=r.on*(.2*log(84.79318771573914)-.8);
   r.f1=-r.f0/(1+.04*r.f0);
   double *x,*p,*s,*b,*F,*E;cd *y;
   for(auto a:{&x,&p,&s,&b,&F,&E}){CK(cudaMalloc(a,N*sizeof(double)));}
   CK(cudaMalloc(&y,2*N*sizeof(cd)));
   cufftHandle plan;CK(cufftPlan1d(&plan,N,CUFFT_Z2Z,2));
   std::vector<double> values(G+7);
   for(int sign:{1,-1}){
       init<<<G,64>>>(r,x,p,sign);
       for(int j=0;j<=4*r.P;j++){
          if(j==0||(j>=4&&!(j&(j-1)))){
             pack<<<G,64>>>(r,y,x,p);
             CK(cufftExecZ2Z(plan,y,y,CUFFT_FORWARD));
             score<<<G,64>>>(r,y,E);
             CK(cudaMemcpy(values.data(),E,(G+7)*sizeof(double),cudaMemcpyDeviceToHost));
             long double total=0;
             for(int t=0;t<G;t++)total+=values[t];
             if(!std::isfinite(total))exit(4);
             printf("%d %d %d %.20Lg %.17g %.17g %.17g %.17g\n",r.id,sign,j/4,total,values[G],
                     values[G+1]+values[G+2],values[G+3]+values[G+4],values[G+5]+values[G+6]);
          }
          if(j==4*r.P)break;
          smooth<<<G,64>>>(r,x,s,b);
          grad<<<G,64>>>(r,s,b,F);
          evolve<<<G,64>>>(r,(j%4==0||j%4==3)?r.f0:r.f1,x,p,F);
          std::swap(p,x);
       }
   }
   fflush(stdout);CK(cufftDestroy(plan));CK(cudaFree(y));
   for(auto a:{x,p,s,b,F,E}){CK(cudaFree(a));}
}
int main(){
  Run r;
  while(scanf("%d%d%d%d%d%lf%lf",&r.id,&r.n,&r.N,&r.blend,&r.P,&r.gamma,&r.phi)==7){
    for(auto &v:r.I)if(scanf("%d",&v)!=1)exit(4);
    for(auto &v:r.A)if(scanf("%lf",&v)!=1)exit(4);
    for(auto &v:r.z)if(scanf("%lf",&v)!=1)exit(4);
    run(r);
  }
}
