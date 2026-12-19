#include <string>
#include <cuda_runtime.h>
#include <cstdio>
#include <vector>
#include <cstdlib>
#include <cmath>
#include <ctime>
#include <cassert>
#include <chrono>
#include <algorithm>
using namespace std;
#ifdef FP64
using T=double;
#else
using T=float;
#endif
#define CK(x) do{cudaError_t r=(x);if(r!=cudaSuccess){fprintf(stderr,"%s error line %d\n",cudaGetErrorString(r),__LINE__);exit(3);}}while(0)
__constant__ double dprof[9];
__constant__ double cs[5]={1.,.30901699437494745,-.8090169943749473,-.8090169943749473,.30901699437494745};
__constant__ double sn[5]={0.,.9510565162951535,.5877852522924732,-.5877852522924732,-.9510565162951535};
__device__ inline T Hexp(T x){
#ifdef FP64
 return exp(x);
#else
 return __expf(x);
#endif
}
__device__ inline T HT(T x){
#ifdef FP64
 return tanh(x);
#else
 return tanhf(x);
#endif
}
__device__ inline T C(T x){T t=HT(x);return Hexp(t+T(.5)*t*t);}
__device__ inline T V(T x){return Hexp(T(.5)*HT(4*HT(x)));}
__device__ inline int idx(int x,int y,int z,int w,int N){return (((x*N+y)*5+z)*N+w);}
__device__ inline int wrap(int x,int n){return x<0?x+n:(x>=n?x-n:x);}
__device__ inline double psi(double r,const double *profile){
 double a=r*100;int i=int(a);return i+1>=int(dprof[8])?0:profile[i]+(profile[i+1]-profile[i])*(a-i);
}
__global__ void init(T*q,T*p,T*v,T*b,T*qq,T*vv,double*pr,int N,int R,T fac,T amp,int free_mode,int bc,T seed){
 int r=blockIdx.x/(1+(N-1)/blockDim.x),w=(blockIdx.x%(1+(N-1)/blockDim.x))*blockDim.x+threadIdx.x;
 if(w>=N)return;
 int z=r%5,y=r/5%N,x=r/(5*N),i=r*N+w;
 int dx=x-N/2,dy=y-N/2,dw=w-N/2;
 double rr=sqrt(double(dx*dx+dy*dy+dw*dw)),m=dprof[0];
 double U=psi(rr,pr),s=(rr*100+1<int(dprof[8]))?psi(rr,pr+int(dprof[8])):-m*dprof[1]/(4*M_PI*rr);
 if(bc==2){double k=fmin(1.,fmax(0.,(rr-(N*.5-R))/R));s*=.5*(1+cos(M_PI*k));}
 double a=amp*U*sqrt(10/m)*dprof[3+x%5];
 T t=seed*s+a*cs[z];
 q[i]=qq[i]=t;p[i]=m*a*sn[z];v[i]=vv[i]=free_mode?T(1):V(t);
 b[i]=0;
}
template<int J>__device__ __forceinline__ T sum6(const T*q,int x,int y,int z,int w,int N,int i){
 constexpr int k=(J%5);
 int l=(k*(x%5))%5;
 int xp=wrap(x+J,N),xm=wrap(x-J,N),yp=wrap(y+J,N),ym=wrap(y-J,N);
 int zp=wrap(z+l,5),zm=wrap(z-l,5);
 return q[idx(xp,y,z,w,N)]+q[idx(xm,y,z,w,N)]+q[idx(x,yp,zp,w,N)]+q[idx(x,ym,zm,w,N)]+q[i-w+wrap(w+J,N)]+q[i-w+wrap(w-J,N)];
}
__device__ __forceinline__ T lap(const T*q,int x,int y,int z,int w,int N,int i){
 return (T(6)*q[i]-(T(73920)*sum6<1>(q,x,y,z,w,N,i)+T(13860)*sum6<4>(q,x,y,z,w,N,i)-T(9240)*sum6<6>(q,x,y,z,w,N,i)-T(2464)*sum6<9>(q,x,y,z,w,N,i)+T(2016)*sum6<11>(q,x,y,z,w,N,i)+T(264)*sum6<14>(q,x,y,z,w,N,i)-T(231)*sum6<16>(q,x,y,z,w,N,i))/T(78125))/T(8);
}
struct Rows{T f,b;};
__device__ __forceinline__ Rows rows(const T*q,const T*v,int i,int x,int y,int w,int N){
 T a=q[i],g=v[i],sum=0,grad=0;
 #pragma unroll
 for(int j=0;j<3;j++){
  int b=j==0?x:j==1?y:w,d=j==0?5*N*N:j==1?5*N:1;
  int s=i+(wrap(b+5,N)-b)*d,t=i+(wrap(b-5,N)-b)*d;
  T plus=q[s],minus=q[t],vp=v[s],vm=v[t];
  T c=a*2-plus-minus;
  sum+=(plus-a)*(plus-a)*T(.04)+c*c/T(300);
  grad+=((a-minus)*vm+(a-plus)*g)*T(.04)+(T(2)*g*c-vp*(2*plus-a-q[i+(wrap(b+10,N)-b)*d])-vm*(2*minus-a-q[i+(wrap(b-10,N)-b)*d]))/T(300);
 }
 return {grad,sum};
}

__global__ void draw(const T*q,double*hist,int N,int B,int k) {
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=N*N*N)return;
 int x=i/(N*N),y=i/N%N,w=i%N;
 int a=x-N/2,b=y-N/2,c=w-N/2;
 int r2=a*a+b*b+c*c;
 if(abs(r2-B*B)>B)return;
 double val=0;
 for(int z=0;z<5;z++) val+=q[idx(x,y,z,w,N)];
 atomicAdd(hist+k,val*.2*sqrt(double(r2)));
 if(k==0)atomicAdd(hist+10000,1.);
}
__device__ inline T sampleR(const double*hist,T u,T r){
 if(u<0)return T(0);
 int i=int(u);T x=u-i;
 return T(((1-x)*hist[i]+x*hist[i+1])/(hist[10000]*r));
}
template<bool linear,bool save>__global__ void step(const T* __restrict__ q,const T* __restrict__ p,const T* __restrict__ v,T* __restrict__ qq,T* __restrict__ pp,T* __restrict__ vv,T* __restrict__ loss,T* __restrict__ en,int N,T ro,T width,T damp,T dt,int first,int bc,const double*hist,int tick){
 int r=blockIdx.x/(1+(N-1)/blockDim.x),w=(blockIdx.x%(1+(N-1)/blockDim.x))*blockDim.x+threadIdx.x;
 if(w>=N)return;
 int z=r%5,y=r/5%N,x=r/(5*N),i=r*N+w;
 int dx=x-N/2,dy=y-N/2,dw=w-N/2;
 T a=q[i],g=v[i],u=p[i],rad=sqrtf(float(dx*dx+dy*dy+dw*dw));
 bool fixed=bc==1 && rad>=ro;
 T target=0,next=0,previous=0;
 if(rad>ro-width){
   T vtime=tick-(rad-(ro-24))/dt;
   next=sampleR(hist,vtime+1,rad);
   previous=sampleR(hist,vtime-1,rad);
   if(!fixed)target=(next-previous)/(2*dt*C(a));
 }
 T lambda=lap(q,x,y,z,w,N,i);
 Rows G=rows(q,v,i,x,y,w,N);
 T f=lambda+G.f;
 T shift=1;
 if(!linear){
  T t=HT(a),l=HT(4*t);
  shift=Hexp(t+T(.5)*t*t);
  f+=g*(1-l*l)*(1-t*t)*G.b;
 }
 T t=bc==1?max(T(0),(rad-ro+width)/width):T(0);
 T sigma=damp*t*t;
 f-=sigma*target/shift;
 T delta=dt*(first?T(.5):T(1.));
 T pu=fixed?0:((1-T(.5)*delta*sigma)*u-delta*shift*f)/(1+T(.5)*delta*sigma);
 T pavg=first?u:T(.5)*(u+pu);
 if(save) en[i]=T(.5)*(pavg*pavg+a*lambda+g*G.b);
 if(fixed){
    qq[i]=next;vv[i]=V(next);pp[i]=0;
    loss[i]-=.5*(next-previous)*f;return;}
 if(sigma>0&&!first)loss[i]+=dt*sigma*pavg*(pavg-target);
 T b=dt*pu;
 if(!linear){
  T l=C(a+b*T(.5)*shift),k=C(a+b*T(.5)*l),s=C(a+b*k);
  b*= (shift+2*l+2*k+s)/T(6);
 }
 T out=a+b;
 qq[i]=out;pp[i]=pu;vv[i]=linear?T(1):V(out);
}
constexpr int NS=30;
struct Stat{double u[NS];};
__global__ void measure(const T*q,const T*p,const T*pp,const T*en,const T*loss,const double*pr,Stat*buf,int N,int R,int first){
 constexpr int bs=128;
 int j=blockIdx.x*bs+threadIdx.x;
 double m=dprof[0];
 Stat a={};
 if(j<N*N*N){
  int x=j/(N*N),y=(j/N)%N,w=j%N;
  double re=0,im=0,pe=0,pm=0,br=0,bi=0,ur=0,ui=0,av=0,ap=0,energy=0,out=0;
  int dx=x-N/2,dy=y-N/2,dw=w-N/2;
  double r2=dx*dx+dy*dy+dw*dw,r=sqrt(r2);
  for(int z=0;z<5;z++){
   int i=idx(x,y,z,w,N);
   double h=q[i]*.2,v=(first?p[i]:.5*(p[i]+pp[i]))*.2;
   av+=h;ap+=v;
   re+=h*cs[z];im-=h*sn[z];pe+=v*cs[z];pm-=v*sn[z];
   br+=h*cs[(2*z)%5];bi-=h*sn[(2*z)%5];ur+=v*cs[(2*z)%5];ui-=v*sn[(2*z)%5];
   energy+=en[i]*.2;out+=loss[i]*.2;
  }
  double A=m*(re*re+im*im)+(pe*pe+pm*pm)/m;
  double B=m*(br*br+bi*bi)+(ur*ur+ui*ui)/m;
  double J=2*(im*pe-re*pm);
  double phi=psi(r,pr)*sqrt(5/(2*m))*dprof[3+x%5];
  a.u[0]=A;a.u[1]=B;a.u[2]=J;a.u[3]=2*(bi*ur-br*ui);a.u[4]=r2*A;
  a.u[5]=r<=R?A:0;a.u[6]=r<=2*R?A:0;a.u[7]=r<=3*R?A:0;
  a.u[8]=r<=2*R?J:0;a.u[9]=r<=2*R?B:0;
  a.u[10]=energy;a.u[11]=out;
  a.u[12]=av;a.u[13]=ap;a.u[14]=ap*ap*.5;
  a.u[15]=r==0?av:0;a.u[16]=r==0?ap:0;
  a.u[17]=phi*(m*re-pm);a.u[18]=phi*(m*im+pe);
  a.u[19]=av*phi*phi*2*m;a.u[20]=r<=R?energy:0;
  a.u[21]=A*dx*dx;a.u[22]=A*dy*dy;a.u[23]=A*dw*dw;
  a.u[24]=r<=R/2.?A:0;a.u[25]=r<=R/4.?A:0;
  a.u[26]=r>=3*R?A:0;a.u[27]=A*A;a.u[28]=r<=2*R?ap*ap*.5:0;a.u[29]=r<=2*R?energy:0;
 }
 __shared__ double sh[NS][4];
 for(int l=0;l<NS;l++){
  double v=a.u[l];for(int t=16;t;t/=2)v+=__shfl_down_sync(0xffffffff,v,t);
  if((threadIdx.x%32)==0)sh[l][threadIdx.x/32]=v;
 }
 __syncthreads();
 if(threadIdx.x<NS){int l=threadIdx.x;buf[blockIdx.x].u[l]=sh[l][0]+sh[l][1]+sh[l][2]+sh[l][3];}
}
__global__ void reduce(Stat*b,int n,Stat*ans){
 int l=threadIdx.x;
 if(l<NS){
  double a=0;for(int j=blockIdx.x;j<n;j+=gridDim.x)a+=b[j].u[l];
  ans[blockIdx.x].u[l]=a;
 }
}
template<class U>U*alloc(size_t n){U*a;CK(cudaMalloc(&a,n*sizeof(U)));return a;}
int main(int argc,char**argv){
 int N=atoi(argv[1]),R=atoi(argv[2]);T dt=atof(argv[3]),Tmax=atof(argv[4]),period=atof(argv[5]);
 int bc=atoi(argv[6]),lin=atoi(argv[7]);T amp=atof(argv[8]),seed=atof(argv[9]),damp=atof(argv[10]),width=atof(argv[11]);
 assert(N%10==0&&N<740&&N>40);
 FILE*fp=fopen(("profile"+to_string(R)+".bin").c_str(),"rb");if(!fp)return 1;
 double params[9];if(fread(params,sizeof(double),9,fp)!=9)return 1;
 vector<double> data(2*int(params[8]));if(fread(data.data(),8,data.size(),fp)!=data.size())return 1;fclose(fp);
 CK(cudaMemcpyToSymbol(dprof,params,9*sizeof(double)));
 auto pr=alloc<double>(data.size());CK(cudaMemcpy(pr,data.data(),8*data.size(),cudaMemcpyHostToDevice));
 size_t n=size_t(N)*N*N*5,nb=(n/5+127)/128;
 auto q=alloc<T>(n),p=alloc<T>(n),v=alloc<T>(n),qq=alloc<T>(n),pp=alloc<T>(n),vv=alloc<T>(n),b=alloc<T>(n),e=alloc<T>(n);
 auto buf=alloc<Stat>(nb),tmp=alloc<Stat>(2048),ans=alloc<Stat>(1);
 constexpr int block=128;int grid=N*N*5*((N+block-1)/block);
 init<<<grid,block>>>(q,p,v,b,qq,vv,pr,N,R,1,amp,lin,bc,seed);
 CK(cudaGetLastError());CK(cudaMemset(pp,0,n*sizeof(T)));CK(cudaDeviceSynchronize());
 auto hist=alloc<double>(10001);CK(cudaMemset(hist,0,10001*sizeof(double)));
 auto start=chrono::steady_clock::now();
 time_t begin=time(nullptr);
 int limit=argc>12?atoi(argv[12]):0;
 for(int k=0;k<=lround(Tmax/dt);k++){
  draw<<<(N*N*N+255)/256,256>>>(q,hist,N,N/2-40,k);
  bool sample=k%lround(period/dt)==0;
  #define UPDATE(A,B) step<A,B><<<grid,block>>>(q,p,v,qq,pp,vv,b,e,N,N/2-16,width,damp,dt,k==0,bc,hist,k)
  if(sample){if(lin){UPDATE(true,true);}else{UPDATE(false,true);}}
  else{if(lin){UPDATE(true,false);}else{UPDATE(false,false);}}
  if(sample){
   CK(cudaGetLastError());
   measure<<<nb,128>>>(q,p,pp,e,b,pr,buf,N,R,k==0);reduce<<<2048,32>>>(buf,nb,tmp);reduce<<<1,32>>>(tmp,2048,ans);
   Stat h;CK(cudaMemcpy(&h,ans,sizeof(Stat),cudaMemcpyDeviceToHost));CK(cudaDeviceSynchronize());
   printf("%.10g",k*dt);for(double x:h.u){printf(" %.14g",x);if(!isfinite(x))return 3;}printf("\n");fflush(stdout);
   if(limit&&time(nullptr)>begin+limit)return 4;
  }
  swap(p,pp);swap(q,qq);swap(v,vv);
 }
 fprintf(stderr,"%d R%d dt%g end%g %g seconds\n",N,R,double(dt),double(Tmax),chrono::duration<double>(chrono::steady_clock::now()-start).count());
}
