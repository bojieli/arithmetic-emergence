#include <cuda_runtime.h>
#include <algorithm>
#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <chrono>
using namespace std;
#ifndef SCALAR
constexpr int C=125;
#else
constexpr int C=1;
#endif

__constant__ int edges[125][5];
#define CUDA(x) do{cudaError_t e=(x);if(e!=cudaSuccess){fprintf(stderr,"%s at %d\n",cudaGetErrorString(e),__LINE__);exit(1);}}while(0)
template<bool read> __global__ void step(const double *a,double *b,int N,double h,double dt,int it,const double *aux,double *out){
 int n=N+1,n2=n*n,D=n*n2,c=blockIdx.y,p=blockIdx.x*blockDim.x+threadIdx.x;
 const double *u=a+D*c;double *old=b+D*c;
 int i=p/n2,j=p/n%n,k=p%n;
 double ih=1/(12*h*h);
 double val[21]={};
 if(p<D){
 const double *g=aux,*wt=g+D,*rr=wt+D,*ell=rr+D,*mask=ell+D,*inv=mask+D,*lamb=inv+D;
 auto stencil=[&](const double* f,int i,int j,int k){
  auto line=[&](int p,int m){
   if(p==N)return 24*(f[-m]-f[0]);
   if(p==N-1)return 12*(f[-m]+f[m]-2*f[0]);
   return 16*(f[m]+f[(p==0?1:-1)*m])-f[2*m]-f[(p==0?2:p==1?0:-2)*m]-30*f[0];
  };
  return ih*(line(i,n2)+line(j,n)+line(k,1));
 };

 double lap=stencil(u+p,i,j,k);
 double x=u[p],m=0;
 auto sq=[](double z){return z*(2+z);};
 m=4*sq(x);
 for(int t=1;t<5;t++)m-=sq(a[edges[c][t]*D+p]);
 m*=.125;
 double f=lap-mask[p]*x-.5*(1+x)*m;
     if(read){
      double v=it?((x-old[p])/dt+.5*dt*f)*inv[p]:old[p];
      double dens=.5*v*v+sq(x)*m/8;
      
      if(rr[p]<160.){
       auto dv=[&](int z,int s){return z==0?0.:(8*(u[p+s]-u[p-s])+(z==1?x:u[p-2*s])-u[p+2*s])/(12*h);};
       double dx=dv(i,n2),dy=dv(j,n),dz=dv(k,1),R=rr[p];
       double dr=R?h*(i*dx+j*dy+k*dz)/R:0.;
       double kin=.5*v*v,pot=sq(x)*m/8,gg=.5*(dx*dx+dy*dy+dz*dz);
       double jac=wt[p]/C;
       double a0=fmin(1.,(160.-R)/80),b0=1-a0;
       double a2=a0*a0,b2=b0*b0,a4=a2*a2,b4=b2*b2;
       double chi=jac*a4*a0*(126+a0*(-420+a0*(540+a0*(-315+70*a0))));
       double w=jac*(630./80.)*a4*b4;
       val[8]+=chi*(kin+gg+pot);
       val[9]+=chi*.5*x*m;
       val[10]-=chi*v*(R*dr+x);
       val[11]+=w*(R*(dr*dr+kin-gg-pot)+x*dr);
       val[12]+=chi*v;
       val[13]+=w*dr;
       val[14]-=w*v*dr;
       val[15]-=w*x/(R?R:1.);
       val[16]+=w*v;
       val[17]+=chi*lap;
       val[18]+=chi*(x<=-1);
       val[20]+=dt*dt*.125*(chi-R*w)*f*f;
       val[19]+=w*(v+dr+x/(R?R:1.))*(v+dr+x/(R?R:1.));
      }

      if(rr[p]<=100.){
       auto grad=[&](int z,int s){return z==0?0.:(8*(u[p+s]-u[p-s])+(z==1?x:u[p-2*s])-u[p+2*s])/(12*h);};
       double gx=grad(i,n2),gy=grad(j,n),gz=grad(k,1);
       double de=wt[p]*(dens+.5*(gx*gx+gy*gy+gz*gz))/C;
       val[1]+=de;if(rr[p]<=50)val[0]+=de;
       val[5]+=de*ell[p];val[6]+=de*rr[p]*rr[p];
      }
      val[2]+=wt[p]*(dens-.5*x*lap+.5*mask[p]*x*x)/C;
      if(!p){val[3]+=x/C;val[7]+=x*x/C;}
      if(p==int(round(100/h))*n2)val[4]+=x/C;
     }
     old[p]=it?((2*x-lamb[p]*old[p]+dt*dt*f)*inv[p]):x+dt*(old[p]+.5*dt*(f-g[p]*old[p]));

 }
 if(read){
  __shared__ double rows[21][8];
  int lane=threadIdx.x%32,w=threadIdx.x/32;
  for(int q=0;q<21;q++){
   double x=val[q];
   for(int offset=16;offset;offset/=2)x+=__shfl_down_sync(0xffffffff,x,offset);
   if(!lane)rows[q][w]=x;
  }
  __syncthreads();
  if(threadIdx.x<21){
   double z=0;for(int k=0;k<8;k++)z+=rows[threadIdx.x][k];
   atomicAdd(out+threadIdx.x,z);
  }
 }
}
int main(int argc,char **av){
 if(argc<9)return 1;
 int N=atoi(av[1]),n=N+1,n2=n*n,D=n*n2;
 double h=atof(av[2]),dt=atof(av[3]),T=atof(av[4]),stretch=atof(av[5]),layer=atof(av[6]),drag=atof(av[7]);int bc=atoi(av[8]);bool linear=argc>9&&atoi(av[9]);
 if(layer<160||N*h<=160+2*h||linear||C!=125)return 3;
 if(N<5||h<=0||dt<=0||T<0||stretch<=0||layer>=N*h||layer<=100||N*h<=100+2*h||drag<0||N>252||round(1/dt)<1||fabs(round(1/dt)*dt-1)>1e-8)return 3;
 int ids[125][5];double seed[2][2][125];
 FILE *file=fopen("init.bin","rb");if(!file||fread(ids,sizeof(ids),1,file)!=1||fread(seed,sizeof(seed),1,file)!=1)return 2;
 vector<double> a((size_t)D*C),b(a.size()),g(D),wt(D),rr(D),ell(D),src(D),mask(D),inv(D),lamb(D);
 auto time0=chrono::steady_clock::now();
 auto pos=[&](int i,int j,int k){return i*n2+j*n+k;};
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<n;k++){
  int p=pos(i,j,k);
  double x=i*h,y=j*h,z=k*h,r=sqrt(x*x+y*y+z*z),e=x*x/pow(stretch,2)+y*y*pow(stretch,2)+z*z;
  rr[p]=r;wt[p]=(i&&i<N?2:1)*(j&&j<N?2:1)*(k&&k<N?2:1)*h*h*h;
  ell[p]=(x*x-y*y);src[p]=-exp(-r*r/(2*35.*35.))/(35.*35.);
  double f1=exp(-e/(2*70.*70.)),f2=exp(-r*r/288.);
  for(int c=0;c<C;c++){
   if(C==1)continue;
   a[c*D+p]=seed[0][0][c]*f1+seed[1][0][c]*f2;
   b[c*D+p]=seed[0][1][c]*f1+seed[1][1][c]*f2;
  }
  int nb=(i==N)+(j==N)+(k==N);
  double eta=bc?2.*nb*N/max(r,1.):0;
  double sponge=drag*pow(max(0.,(max({x,y,z})-layer)/(N*h-layer)),3);
  g[p]=sponge+eta;mask[p]=eta/max(r,1.);
  inv[p]=1/(1+.5*dt*g[p]);lamb[p]=1-.5*dt*g[p];
 }
 double ih=1/(12*h*h);

 if(linear||C!=125||D>17000000)return 4;
 double *x,*y,*aux,*out;
 size_t bytes=a.size()*sizeof(double);
 CUDA(cudaMalloc(&x,bytes));CUDA(cudaMalloc(&y,bytes));CUDA(cudaMalloc(&aux,7*D*8));CUDA(cudaMalloc(&out,168));
 CUDA(cudaMemcpyToSymbol(edges,ids,sizeof(ids)));
 CUDA(cudaMemcpy(x,a.data(),bytes,cudaMemcpyHostToDevice));CUDA(cudaMemcpy(y,b.data(),bytes,cudaMemcpyHostToDevice));
 int z=0;for(auto field:{&g,&wt,&rr,&ell,&mask,&inv,&lamb}){CUDA(cudaMemcpy(aux+D*z++,field->data(),D*8,cudaMemcpyHostToDevice));}
 dim3 blocks((D+255)/256,C);
 int every=round(1/dt);
 for(int it=0;it<=round(T/dt);it++){
  if(it%every==0){
   CUDA(cudaMemset(out,0,168));
   step<true><<<blocks,256>>>(x,y,N,h,dt,it,aux,out);
   double v[21];CUDA(cudaMemcpy(v,out,168,cudaMemcpyDeviceToHost));
   for(double q:v)if(!isfinite(q))return 5;
   printf("%.9g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.6g",it*dt,v[0],v[1],v[2],v[3],v[4],v[5]/max(v[6],1e-30),sqrt(max(0.,v[7]-v[3]*v[3])),chrono::duration<double>(chrono::steady_clock::now()-time0).count()); for(int ix=8;ix<21;ix++)printf(" %.14g",v[ix]);puts("");fflush(stdout);
  }else step<false><<<blocks,256>>>(x,y,N,h,dt,it,aux,out);
  swap(x,y);
 }
}
