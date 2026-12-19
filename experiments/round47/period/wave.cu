#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include <vector>
#ifdef __CUDACC__
#include <cuda_runtime.h>
#define HD __host__ __device__
#define CK(x) do {cudaError_t ret=x;if(ret!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(ret));exit(1);}}while(0)
#else
#define HD
#endif
struct Cfg{int m,n,p,r,c,axis,d,T;double eps;};
HD int center(int i,int n){return i<(n+1)/2?i:i-n;}
HD double phase(int z,Cfg g){return 6.2831853071795864769*(double(((g.r*z)%g.p+g.p)%g.p)/g.p);}
HD double launch(int i,Cfg g,double t){
 int j=i/g.p,x=center(j%g.m,g.m),y=center(j/g.m%g.m,g.m),w=center(j/(g.m*g.m),g.n);
 int a=g.axis==0?x:w;
 return exp(-.06*(x*x+y*y+w*w))*(cos(1.1*t)+g.eps*cos(phase(i%g.p,g)+1.3*t-.55*a));
}
HD double advance(int i,const double*u,double prev,Cfg g){
 int p=g.p,m=g.m,z=i%p,j=i/p,x=j%m,y=j/m%m,w=j/(m*m),a=p*m,b=m*a;
 int k=(x*g.c)%p;
 double val=u[i];
 double s=u[i+(x==m-1?p-a:p)]+u[i+(x?-p:a-p)];
 s+=u[i+(y==m-1?a-b:a)+(z+k>=p?k-p:k)];
 s+=u[i+(y?-a:b-a)+(z<k?p-k:-k)];
 s+=u[i+(w==g.n-1?b-g.n*b:b)];
 s+=u[i+(w?-b:g.n*b-b)];
 return 2*val-prev+(s+(-7+.1*log(fmax(val*val,1.e-100)))*val)/(g.d*g.d);
}
constexpr int K=10;
HD void observe(int j,const double*u,const double*v,Cfg g,double *res){
 double A=0,B=0,C=0,D=0,a=0,b=0,L=0;
 for(int z=0;z<g.p;z++){
   int i=j*g.p+z;
   double q=u[i],w=(q-v[i])*g.d,t=phase(z,g),x=cos(t),y=sin(t);
   A+=q*x;B+=q*y;C+=w*x;D+=w*y;a+=q;b+=w;L+=q*q+w*w;
 }
 double tag=2*(A*A+B*B+C*C+D*D)/(g.p*g.p),neutral=(a*a+b*b)/(g.p*g.p);
 int x=center(j%g.m,g.m),y=center(j/g.m%g.m,g.m),w=center(j/(g.m*g.m),g.n);
 res[0]=tag;res[1]=tag*x;res[2]=tag*y;res[3]=tag*w;
 res[4]=tag*(x*x+y*y+w*w);res[5]=neutral;res[6]=L/g.p-neutral-tag;
 res[7]=neutral*x;res[8]=neutral*y;res[9]=neutral*w;
}
#ifdef __CUDACC__
__global__ void init(double*u,double*v,Cfg g,int N){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i<N){u[i]=launch(i,g,0);v[i]=launch(i,g,-1./g.d);}
}
__global__ void step(const double* __restrict__ u,double* __restrict__ v,Cfg g,int N){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i<N)v[i]=advance(i,u,v[i],g);
}
__global__ void sample(const double*u,const double*v,Cfg g,int L,double*out){
 __shared__ double s[K][128];
 int t=threadIdx.x,i=blockIdx.x*128+t;
 double r[K]={};if(i<L)observe(i,u,v,g,r);
 for(int a=0;a<K;a++)s[a][t]=r[a];
 for(int stride=64;stride;stride/=2){
  __syncthreads();
  if(t<stride)for(int a=0;a<K;a++)s[a][t]+=s[a][t+stride];
 }
 if(t==0)for(int a=0;a<K;a++)out[K*blockIdx.x+a]=s[a][0];
}
#endif
void run(Cfg g){
 int L=g.m*g.m*g.n,N=L*g.p,blocks=(L+127)/128;
 std::vector<double> out(blocks*K);
 double *u,*v;
#ifdef __CUDACC__
 double*buf;
 CK(cudaMalloc(&u,8ULL*N));CK(cudaMalloc(&v,8ULL*N));CK(cudaMalloc(&buf,8ULL*blocks*K));
 init<<<(N+255)/256,256>>>(u,v,g,N);
#else
 std::vector<double> U(N),V(N);u=U.data();v=V.data();
 for(int i=0;i<N;i++){u[i]=launch(i,g,0);v[i]=launch(i,g,-1./g.d);}
#endif
 for(int t=0;t<=g.T*g.d;t++){
  if(t%(2*g.d)==0){
   double total[K]={};
#ifdef __CUDACC__
   sample<<<blocks,128>>>(u,v,g,L,buf);
   CK(cudaGetLastError());CK(cudaMemcpy(out.data(),buf,8ULL*blocks*K,cudaMemcpyDeviceToHost));
   for(int b=0;b<blocks;b++)for(int j=0;j<K;j++)total[j]+=out[K*b+j];
#else
   for(int i=0;i<L;i++){double r[K];observe(i,u,v,g,r);for(int j=0;j<K;j++)total[j]+=r[j];}
#endif
   printf("%d %d %d %d %d %d %d %d %.6g %d",g.m,g.n,g.p,g.r,g.c,g.axis,g.d,g.T,g.eps,t/g.d);
   for(double x:total){if(!std::isfinite(x))exit(2);printf(" %.17g",x);}
   puts("");fflush(stdout);
  }
  if(t==g.T*g.d)break;
#ifdef __CUDACC__
  step<<<(N+255)/256,256>>>(u,v,g,N);
#else
  for(int i=0;i<N;i++)v[i]=advance(i,u,v[i],g);
#endif
  std::swap(u,v);
 }
#ifdef __CUDACC__
 CK(cudaFree(u));CK(cudaFree(v));CK(cudaFree(buf));
#endif
 fprintf(stderr,"done %d %d %d %d %d %d %d %d\n",N,g.p,g.r,g.c,g.axis,g.d,g.T,g.m);
}
int main(){
#ifdef __CUDACC__
 int count=0; CK(cudaGetDeviceCount(&count));if(count!=1)return 4;
 cudaDeviceProp prop;CK(cudaGetDeviceProperties(&prop,0));fprintf(stderr,"%s\n",prop.name);
#endif
 Cfg g;
 while(scanf("%d%d%d%d%d%d%d%d%lf",&g.m,&g.n,&g.p,&g.r,&g.c,&g.axis,&g.d,&g.T,&g.eps)==9){
  if(g.m%g.p||g.r>=g.p||g.c<0||1LL*g.m*g.m*g.n*g.p>1900000000LL)return 3;
  run(g);
 }
}
