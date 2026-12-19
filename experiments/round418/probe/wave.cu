// Round418: long-wave (cell-uniform) branch of the R372 canonical rule with the round413 4.6 helicity-2 probe terms.
//
// The subspace of configurations that do not depend on the counter z is exactly invariant: the steps permute the
// counter, and a counter-independent field is unchanged by the twist; F is elementwise; the fifth-step gradient does
// not touch the counter.  On that subspace the 625-class lattice reduces to ONE scalar field on the physical lattice,
// and the mass operator lap() becomes the same seven-term stencil with the counter shift dropped.  Stencils and
// coefficients below are copied verbatim from round392/core/core.cu (lap, rows), which is why the vacuum dispersion
// check omega(k) = sqrt(G_h+M_h) validates this file against that one.
//
// Dressed mass operator (derivation in build_probe.py):  Lambda = (1-Phi) lap(F) + F lap(Phi) - lap(Phi F)
// Kinetic multiplier:  dQ/dt = (1 + 4 Phi) P.
//
// argv: Nx Ny Nw dt Tmax period amp k omega bx w0 sperp spar A rc unif pmode plane
//   plane 0 = Gaussian pulse in all three directions, 1 = uniform (plane wave filling the box),
//         2 = Gaussian in x,y and plane wave along w (continuous beam; k must satisfy k*Nw = 2 pi n)
#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <chrono>
using namespace std;
#ifdef FP64
using T=double;
#else
using T=float;
#endif
#define CK(x) do{cudaError_t r=(x);if(r!=cudaSuccess){fprintf(stderr,"%s error line %d\n",cudaGetErrorString(r),__LINE__);exit(3);}}while(0)
struct Box{int nx,ny,nw;};
__constant__ Box B;
__device__ inline int wrap(int x,int n){return x<0?x+n:(x>=n?x-n:x);}
__device__ inline int idx(int x,int y,int w){return (x*B.ny+y)*B.nw+w;}
template<int J>__device__ __forceinline__ T sum6(const T*q,int x,int y,int w){
 return q[idx(wrap(x+J,B.nx),y,w)]+q[idx(wrap(x-J,B.nx),y,w)]+q[idx(x,wrap(y+J,B.ny),w)]+q[idx(x,wrap(y-J,B.ny),w)]+q[idx(x,y,wrap(w+J,B.nw))]+q[idx(x,y,wrap(w-J,B.nw))];
}
__device__ __forceinline__ T lap(const T*q,int x,int y,int w,int i){
 return (T(6)*q[i]-(T(73920)*sum6<1>(q,x,y,w)+T(13860)*sum6<4>(q,x,y,w)-T(9240)*sum6<6>(q,x,y,w)-T(2464)*sum6<9>(q,x,y,w)+T(2016)*sum6<11>(q,x,y,w)+T(264)*sum6<14>(q,x,y,w)-T(231)*sum6<16>(q,x,y,w))/T(78125))/T(8);
}
struct Rows{T f,b;};
__device__ __forceinline__ Rows rows(const T*q,int i,int x,int y,int w){
 T a=q[i],sum=0,grad=0;
 #pragma unroll
 for(int j=0;j<3;j++){
  int bb=j==0?x:j==1?y:w,n=j==0?B.nx:j==1?B.ny:B.nw,d=j==0?B.ny*B.nw:j==1?B.nw:1;
  int s=i+(wrap(bb+5,n)-bb)*d,t=i+(wrap(bb-5,n)-bb)*d;
  T plus=q[s],minus=q[t];
  T c=a*2-plus-minus;
  sum+=((plus-a)*(plus-a)+(minus-a)*(minus-a))*T(.02)+c*c/T(300);
  grad+=((a-minus)+(a-plus))*T(.04)+(T(2)*c-(2*plus-a-q[i+(wrap(bb+10,n)-bb)*d])-(2*minus-a-q[i+(wrap(bb-10,n)-bb)*d]))/T(300);
 }
 return {grad,sum};
}
// exact potential and radial force of a uniform ball: Phi = -A/r outside, C^1 matched inside
__device__ inline void ballphi(double dx,double dy,double dw,double A,double rc,double*pv,double*pgx){
 double r2=dx*dx+dy*dy+dw*dw,r=sqrt(r2);
 if(r>=rc){*pv=-A/r;*pgx=A*dx/(r2*r);}
 else{*pv=-A*(3*rc*rc-r2)/(2*rc*rc*rc);*pgx=A*dx/(rc*rc*rc);}
}
__global__ void mkphi(T*phi,T*gphi,double A,double rc,double unif){
 long tot=(long)B.nx*B.ny*B.nw,j=(long)blockIdx.x*blockDim.x+threadIdx.x; if(j>=tot)return;
 int x=j/((long)B.ny*B.nw),y=(j/B.nw)%B.ny,w=j%B.nw;
 double v,gx;ballphi(x-B.nx/2,y-B.ny/2,w-B.nw/2,A,rc,&v,&gx);
 phi[j]=T(v+unif);gphi[j]=T(gx);
}
__global__ void mklphi(const T*phi,T*lphi){
 long tot=(long)B.nx*B.ny*B.nw,j=(long)blockIdx.x*blockDim.x+threadIdx.x; if(j>=tot)return;
 int x=j/((long)B.ny*B.nw),y=(j/B.nw)%B.ny,w=j%B.nw;
 lphi[j]=lap(phi,x,y,w,int(j));
}
__global__ void init(T*q,T*p,T*v,T*qq,T*vv,T*vg,T*vvg,const T*phi,double amp,double kk,double om,
                     double bx,double w0,double sp,double sl,T pmf,T pkf,int plane){
 int xy=blockIdx.x,w=blockIdx.y*blockDim.x+threadIdx.x; if(w>=B.nw)return;
 int x=xy/B.ny,y=xy%B.ny,i=xy*B.nw+w;
 double dx=double(x-B.nx/2)-bx,dy=y-B.ny/2,dz=double(w-B.nw/2)-w0;
 double env=plane==1?1.:exp(-(dx*dx+dy*dy)/(2*sp*sp));
 if(plane==0)env*=exp(-dz*dz/(2*sl*sl));
 double ph=phi[i];
 T t=T(amp*env*cos(kk*dz));
 q[i]=qq[i]=t;p[i]=T(amp*env*om*sin(kk*dz)/(1.+4.*double(pkf)*ph));
 T vn=t+T(.5)*t*t;v[i]=vv[i]=vn;
 vg[i]=vvg[i]=(pmf*T(ph))*vn;
}
template<bool save>__global__ void step(const T* __restrict__ q,const T* __restrict__ p,const T* __restrict__ v,
   const T* __restrict__ vg,T* __restrict__ qq,T* __restrict__ pp,T* __restrict__ vv,T* __restrict__ vvg,
   const T* __restrict__ phi,const T* __restrict__ lphi,T dt,int first,T pmf,T pkf){
 int xy=blockIdx.x,w=blockIdx.y*blockDim.x+threadIdx.x; if(w>=B.nw)return;
 int x=xy/B.ny,y=xy%B.ny,i=xy*B.nw+w;
 T a=q[i],g=v[i],u=p[i];
 T ph=phi[i],phm=pmf*ph,phk=pkf*ph;
 T lambda=lap(v,x,y,w,i);
 lambda=(T(1)-phm)*lambda+g*(pmf*lphi[i])-lap(vg,x,y,w,i);
 Rows G=rows(q,i,x,y,w);
 T f=(1+a)*lambda+G.f;
 T mult=T(1)+T(4)*phk;
 T delta=dt*(first?T(.5):T(1.));
 T pu=u-delta*f;
 T out=a+dt*(pu*mult);
 T vn=out+T(.5)*out*out;
 qq[i]=out;pp[i]=pu;vv[i]=vn;vvg[i]=phm*vn;
}
constexpr int NS=20;
__global__ void measure(const T*q,const T*p,const T*pp,const T*v,const T*vg,const T*phi,const T*lphi,const T*gphi,
                        int first,T pmf,T pkf,double kk,double w0,double*out){
 double acc[NS]; for(int l=0;l<NS;l++)acc[l]=0;
 long tot=(long)B.nx*B.ny*B.nw,stride=(long)gridDim.x*blockDim.x;
 for(long j=(long)blockIdx.x*blockDim.x+threadIdx.x;j<tot;j+=stride){
  int x=j/((long)B.ny*B.nw),y=(j/B.nw)%B.ny,w=j%B.nw,i=int(j);
  T ph=phi[i],phm=pmf*ph,phk=pkf*ph;
  T g=v[i];
  T lambda=lap(v,x,y,w,i);
  lambda=(T(1)-phm)*lambda+g*(pmf*lphi[i])-lap(vg,x,y,w,i);
  Rows G=rows(q,i,x,y,w);
  double pavg=first?double(p[i]):.5*(double(p[i])+double(pp[i]));
  double pot=.5*(double(g)*double(lambda)+double(G.b));
  double ehat=.5*pavg*pavg+pot;                 // Phi-free kinetic weight: unbiased centroid
  double efull=.5*pavg*pavg*(1.+4.*double(phk))+pot;
  double dx=x-B.nx/2,dy=y-B.ny/2,dw=w-B.nw/2,dz=dw-w0;
  double gx=.5*(double(q[idx(wrap(x+1,B.nx),y,w)])-double(q[idx(wrap(x-1,B.nx),y,w)]));
  double gy=.5*(double(q[idx(x,wrap(y+1,B.ny),w)])-double(q[idx(x,wrap(y-1,B.ny),w)]));
  double gw=.5*(double(q[idx(x,y,wrap(w+1,B.nw))])-double(q[idx(x,y,wrap(w-1,B.nw))]));
  double qv=double(q[i]);
  acc[0]+=efull; acc[1]+=ehat; acc[2]+=ehat*dx; acc[3]+=ehat*dy; acc[4]+=ehat*dw;
  acc[5]+=-pavg*gx; acc[6]+=-pavg*gy; acc[7]+=-pavg*gw;
  acc[8]+=ehat*dx*dx; acc[9]+=ehat*dw*dw; acc[10]+=qv*qv; acc[11]+=pavg*pavg;
  acc[12]+=pavg*pavg*dx; acc[13]+=pavg*pavg*dw;
  acc[14]+=ehat*double(phi[i]); acc[15]+=ehat*double(gphi[i]);
  acc[16]+=qv*cos(kk*dz); acc[17]+=qv*sin(kk*dz);
  acc[18]+=ehat*dy*dy; acc[19]+=ehat*dx*dw;
 }
 __shared__ double sh[NS][8];
 for(int l=0;l<NS;l++){
  double x=acc[l];for(int t=16;t;t/=2)x+=__shfl_down_sync(0xffffffff,x,t);
  if((threadIdx.x%32)==0)sh[l][threadIdx.x/32]=x;
 }
 __syncthreads();
 if(threadIdx.x<NS){int l=threadIdx.x;double x=0;for(int t=0;t<blockDim.x/32;t++)x+=sh[l][t];out[(size_t)blockIdx.x*NS+l]=x;}
}
template<class U>U*alloc(size_t n){U*a;CK(cudaMalloc(&a,n*sizeof(U)));return a;}
int main(int argc,char**argv){
 Box hb2{atoi(argv[1]),atoi(argv[2]),atoi(argv[3])};
 T dt=atof(argv[4]);double Tmax=atof(argv[5]),period=atof(argv[6]);
 double amp=atof(argv[7]),kk=atof(argv[8]),om=atof(argv[9]);
 double bx=atof(argv[10]),w0=atof(argv[11]),sp=atof(argv[12]),sl=atof(argv[13]);
 double A=atof(argv[14]),rc=atof(argv[15]),unif=atof(argv[16]);
 int pmode=atoi(argv[17]),plane=atoi(argv[18]);
 CK(cudaMemcpyToSymbol(B,&hb2,sizeof(Box)));
 T pmf=(pmode==2)?T(0):T(1),pkf=(pmode==1)?T(0):T(1);
 size_t n=(size_t)hb2.nx*hb2.ny*hb2.nw;
 auto q=alloc<T>(n),p=alloc<T>(n),v=alloc<T>(n),qq=alloc<T>(n),pp=alloc<T>(n),vv=alloc<T>(n);
 auto vg=alloc<T>(n),vvg=alloc<T>(n),phi=alloc<T>(n),lphi=alloc<T>(n),gphi=alloc<T>(n);
 constexpr int MB=2048,MT=256;auto buf=alloc<double>((size_t)MB*NS);
 vector<double> hb((size_t)MB*NS);
 {int g3=int((n+255)/256);mkphi<<<g3,256>>>(phi,gphi,A,rc,unif);CK(cudaGetLastError());
  mklphi<<<g3,256>>>(phi,lphi);CK(cudaGetLastError());CK(cudaDeviceSynchronize());}
 dim3 grid(hb2.nx*hb2.ny,(hb2.nw+127)/128);
 init<<<grid,128>>>(q,p,v,qq,vv,vg,vvg,phi,amp,kk,om,bx,w0,sp,sl,pmf,pkf,plane);
 CK(cudaGetLastError());CK(cudaDeviceSynchronize());
 auto start=chrono::steady_clock::now();
 long nst=lround(Tmax/double(dt)),per=lround(period/double(dt));
 for(long k=0;k<=nst;k++){
  bool sample=(k%per==0);
  if(sample)step<true><<<grid,128>>>(q,p,v,vg,qq,pp,vv,vvg,phi,lphi,dt,k==0,pmf,pkf);
  else step<false><<<grid,128>>>(q,p,v,vg,qq,pp,vv,vvg,phi,lphi,dt,k==0,pmf,pkf);
  if(sample){
   CK(cudaGetLastError());
   measure<<<MB,MT>>>(q,p,pp,v,vg,phi,lphi,gphi,k==0,pmf,pkf,kk,w0,buf);
   CK(cudaGetLastError());
   CK(cudaMemcpy(hb.data(),buf,hb.size()*sizeof(double),cudaMemcpyDeviceToHost));CK(cudaDeviceSynchronize());
   double s[NS];for(int l=0;l<NS;l++){double a=0;for(int j2=0;j2<MB;j2++)a+=hb[(size_t)j2*NS+l];s[l]=a;}
   printf("%.10g",double(k)*double(dt));
   for(int l=0;l<NS;l++){printf(" %.14g",s[l]);if(!isfinite(s[l]))return 3;}
   printf("\n");fflush(stdout);
  }
  swap(p,pp);swap(q,qq);swap(v,vv);swap(vg,vvg);
 }
 fprintf(stderr,"%dx%dx%d dt%g end%g %g seconds\n",hb2.nx,hb2.ny,hb2.nw,double(dt),Tmax,chrono::duration<double>(chrono::steady_clock::now()-start).count());
}
