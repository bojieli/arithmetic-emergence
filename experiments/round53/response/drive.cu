#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
#define CK(expr) do{cudaError_t err=(expr);if(err!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(err));exit(1);}}while(0)
const int B=256;
__device__ double sumblock(double x){
 __shared__ double sh[B];int t=threadIdx.x;sh[t]=x;__syncthreads();
 for(int d=B/2;d;d/=2){if(t<d)sh[t]+=sh[t+d];__syncthreads();}
 return sh[0];
}
__host__ __device__ int start(int x){return x*(x+1)*(x+2)/6;}
__device__ int addr(int a,int b,int c){
 int x=max(a,max(b,c)),z=min(a,min(b,c)),y=a+b+c-x-z;
 return start(x)+y*(y+1)/2+z;
}
__device__ int fold(int x,int r){return x<0?-x:(x>r?2*r-x:x);}
struct Grid{int R,N;int *links;double *source,*vol;};
__global__ void prepare(Grid g,double sigma){
 int x=blockIdx.x,y=blockIdx.y;if(x<y)return;
 for(int z=threadIdx.x;z<=y;z+=blockDim.x){
  int j=addr(x,y,z),R=g.R;
  int mult=(x==z?1:(x==y||y==z?3:6))*(x&&x<R?2:1)*(y&&y<R?2:1)*(z&&z<R?2:1);
  g.vol[j]=.04*mult;
  double d=.04*(x*x+y*y+z*z);
  g.source[j]=d<=4.00001?exp(-.5*d/(sigma*sigma)):0.;
  for(int i=0;i<4;i++){
    int h=(i%2?1:-1)*(i<2?5:1);
    g.links[j+(3*i)*g.N]=addr(fold(x+h,R),y,z);
    g.links[j+(3*i+1)*g.N]=addr(x,fold(y+h,R),z);
    g.links[j+(3*i+2)*g.N]=addr(x,y,fold(z+h,R));
  }
 }
}
__device__ double lap(Grid g,const double *u,int j){
 double a=u[j],out=0.;
 #pragma unroll
 for(int c=0;c<2;c++){
  double s=0.;
  #pragma unroll
  for(int d=0;d<6;d++)s+=u[g.links[(d+c*6)*g.N+j]]-a;
  out+=(c?.25:1.)*s;
 }
 return out;
}
__global__ void init(int N,double *u,double *p,double bg){
 int j=blockIdx.x*B+threadIdx.x;if(j<N)u[j]=p[j]=bg;
}
__global__ void step(Grid g,double *u,double *p,double force,double *work){
 int j=blockIdx.x*B+threadIdx.x;
 double w=0;
 if(j<g.N){
  double a=u[j],l=lap(g,u,j),J=(j<286?force*g.source[j]:0.);
  double y=2*a-p[j]+.04*(l-a+(a?.2*a*log(fabs(a)):0.)+J);
  w=.5*(y-p[j])*J*g.vol[j];p[j]=y;
 }
 if(work && blockIdx.x<2){
    double total=sumblock(w);if(!threadIdx.x)work[blockIdx.x]=total;
 }
}
__device__ double V(double a){return a?.05*a*a*(1-2*log(fabs(a))):0.;}
__global__ void energy(Grid g,const double *u,const double *p,double *out){
 int j=blockIdx.x*B+threadIdx.x;
 double e=0;
 if(j<g.N){
   double a=u[j],b=p[j];
   e=.5*g.vol[j]*(25*(a-b)*(a-b)+a*(b-lap(g,p,j))+V(a)+V(b));
 }
 double block=sumblock(e);if(!threadIdx.x)out[blockIdx.x]=block;
}
__global__ void flux(double *u,double *p,double *out){
 int y=blockIdx.x,k=blockIdx.y,r=20*(k+1);
 if(y>r)return;
 double s=0;
 int x=threadIdx.x;
 if(x<=y){
   for(int d=0;d<2;d++){
     int h=d?1:5;
     for(int w=r-h+1;w<=r;w++){
        int i=addr(x,y,w),j=addr(x,y,w+h);
        s+=(d?.25:1.)*(p[i]*u[j]-u[i]*p[j]);
     }
   }
   s*=.5*.04*6*(x==y?1:2)*(x?2:1)*(y?2:1);
 }
 double block=sumblock(s);
 if(!x){out[k*162+y]=block;if(!y)out[k*162+161]=u[start(r)];}
}
struct Model{
 Grid g;
 int blocks,side;
 double *u,*p,*partial,*meas,*work;
 vector<double> tmp;
 Model(int L,double sigma):side(L){
   g.R=5*L/2;g.N=start(g.R+1);blocks=(g.N+B-1)/B;
   CK(cudaMalloc(&g.links,48ULL*g.N));CK(cudaMalloc(&g.source,8ULL*g.N));CK(cudaMalloc(&g.vol,8ULL*g.N));
   CK(cudaMalloc(&u,8ULL*g.N));CK(cudaMalloc(&p,8ULL*g.N));CK(cudaMalloc(&partial,blocks*8ULL));
   CK(cudaMalloc(&meas,701ULL*8*162*8));CK(cudaMalloc(&work,1400ULL*8));tmp.resize(blocks);
   prepare<<<dim3(g.R+1,g.R+1),128>>>(g,sigma);CK(cudaGetLastError());
 }
 ~Model(){for(auto q:{u,p,partial,meas,work,g.vol,g.source})CK(cudaFree(q));CK(cudaFree(g.links));}
 double E(){
   energy<<<blocks,B>>>(g,u,p,partial);CK(cudaMemcpy(tmp.data(),partial,blocks*8ULL,cudaMemcpyDeviceToHost));
   long double total=0;for(double x:tmp)total+=x;
   if(!isfinite((double)total))exit(5);return total;
 }
 double run(int freq,int phase,double a,double bg,int tag,double sigma,double target){
   init<<<blocks,B>>>(g.N,u,p,bg);bool store=tag>=0;
   int ticks=store?700:400;
   double e0=0,e1=0,e2=0,e3=0,e4=0;
   for(int t=0;t<=ticks;t++){
      if(store){
        flux<<<dim3(161,8),B>>>(u,p,meas+t*8*162);
        if(t==0)e0=E();if(t==200)e1=E();if(t==400)e2=E();if(t==500)e3=E();if(t==700)e4=E();
      }
      if(t==ticks)break;
      double ramp=t<50?pow(sin(M_PI*t/100.),2):1.;
      double f=t>=400?0.:a*ramp*sin(2*M_PI*freq*t/400+phase*M_PI/2.);
      step<<<blocks,B>>>(g,u,p,f,store?work+2*t:nullptr);swap(u,p);
   }
   if(!store)return E();
   vector<double> probe(701*8*162),wk(1400);
   CK(cudaMemcpy(probe.data(),meas,probe.size()*8,cudaMemcpyDeviceToHost));
   CK(cudaMemcpy(wk.data(),work,wk.size()*8,cudaMemcpyDeviceToHost));
   printf("CASE %d %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n",tag,side,freq,phase,a,bg,sigma,target,e0,e1,e2,e3,e4);
   for(int t=0;t<=700;t++){
      printf("%d %.17g",t,t<700?wk[2*t]+wk[2*t+1]:0.);
      for(int k=0;k<8;k++){
        double s=0;int j=(t*8+k)*162;
        for(int x=0;x<=20*(k+1);x++)s+=probe[j+x];
        printf(" %.17g %.17g",probe[j+161],s);
      }puts("");
   }
   fflush(stdout);fprintf(stderr,"case %d L%d freq%d phase%d amp %.6g E80 %.9g\n",tag,side,freq,phase,a,e2);
   return e2;
 }
 double calibrate(int freq,int ph,double target){
   double low=0,hi=.0001;
   auto e=[&](double a){return run(freq,ph,a,0.,-1,0.,target);};
   while(e(hi)<target){low=hi;hi*=2;if(hi>1.)exit(6);}
   for(int i=0;i<17;i++){
      double mid=.5*(low+hi);
      if(e(mid)<target)low=mid;else hi=mid;
   }
   return .5*(low+hi);
 }
};
int main(int argc,char**argv){
 int n;CK(cudaGetDeviceCount(&n));if(n!=1)return 2;
 int stage=argc>1?atoi(argv[1]):0;
 double width=stage==3?.45:.8,target=stage==2?.0001:.01;
 Model cal(80,width),mainbox(128,width);
 for(int f:{10,16,22,28,34,40}){
   if(stage==3 && (f==16||f==28||f==40))continue;
   int phase=stage==1;
   double a=cal.calibrate(f,phase,target),e=mainbox.run(f,phase,a,0.,stage,width,target);
   if(abs(e/target-1)>.002){
       a=mainbox.calibrate(f,phase,target);mainbox.run(f,phase,a,0.,stage+10,width,target);
   }
   if(!stage){
      mainbox.run(f,0,-a,0.,4,width,target);
      if(f==10||f==22||f==34){
         Model large(200,width);
         large.run(f,0,a,0.,5,width,target);
         mainbox.run(f,0,a,.001,6,width,target);
         mainbox.run(f,0,-a,.001,7,width,target);
      }
   }
 }
}
