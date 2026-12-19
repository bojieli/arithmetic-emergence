#ifndef CPU
#include <cuda_runtime.h>
#else
#define __constant__
#define __global__
#endif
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
 int n=2*N+1,n2=n*n,D=n*n2;
#ifdef CPU
 for(int c=0;c<C;c++)for(int p=0;p<D;p++){
#else
 int c=blockIdx.y,p=blockIdx.x*blockDim.x+threadIdx.x;
#endif
 const double *u=a+D*c;double *old=b+D*c;
 int i=p/n2,j=p/n%n,k=p%n;
 double ih=1/(12*h*h);
 double val[24]={};
 if(p<D){
 const double *g=aux,*wt=g+D,*rr=wt+D,*ell=rr+D,*mask=ell+D,*inv=mask+D,*lamb=inv+D;
 auto stencil=[&](const double* f,int i,int j,int k){
  auto line=[&](int p,int m){
   if(p==0)return 24*(f[m]-f[0]);
   if(p==2*N)return 24*(f[-m]-f[0]);
   if(p==1||p==2*N-1)return 12*(f[-m]+f[m]-2*f[0]);
   return 16*(f[m]+f[-m])-f[2*m]-f[-2*m]-30*f[0];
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
      double X=(i-N)*h,Y=(j-N)*h,Z=(k-N)*h;
      if(rr[p]<=100.){
       auto grad=[&](int s){return (8*(u[p+s]-u[p-s])+u[p-2*s]-u[p+2*s])/(12*h);};
       double gx=grad(n2),gy=grad(n),gz=grad(1);
       double de=wt[p]*(dens+.5*(gx*gx+gy*gy+gz*gz))/C;
       val[1]+=de;if(rr[p]<=50)val[0]+=de;
       val[5]+=de*ell[p];val[6]+=de*rr[p]*rr[p];
       val[8]=de*X;val[9]=de*Y;val[10]=de*Z;
       val[11]=de*X*X;val[12]=de*Y*Y;val[13]=de*Z*Z;
       val[14]=de*X*Y;val[15]=de*X*Z;val[16]=de*Y*Z;
       double odd=.5*(x-u[D-1-p]);
       val[17]=wt[p]*odd*odd/C;val[18]=wt[p]*x*x/C;
       val[22]=de*X*Y*Z;
       
      }
      val[2]+=wt[p]*(dens-.5*x*lap+.5*mask[p]*x*x)/C;
      val[19]=X*val[2];val[20]=Y*val[2];val[21]=Z*val[2];
      const int origin=(D-1)/2;
      if(p==origin){val[3]+=x/C;val[7]+=x*x/C;}
      if(p==origin+int(round(100/h))*n2)val[4]+=x/C;
      if(p==origin-int(round(100/h))*n2)val[23]+=x/C;
     }
     old[p]=it?((2*x-lamb[p]*old[p]+dt*dt*f)*inv[p]):x+dt*(old[p]+.5*dt*(f-g[p]*old[p]));

 }
#ifdef CPU
 if(read) for(int q=0;q<24;q++)out[q]+=val[q];
 }
#else
 if(read){
  __shared__ double rows[24][8];
  int lane=threadIdx.x%32,w=threadIdx.x/32;
  for(int q=0;q<24;q++){
   double x=val[q];
   for(int offset=16;offset;offset/=2)x+=__shfl_down_sync(0xffffffff,x,offset);
   if(!lane)rows[q][w]=x;
  }
  __syncthreads();
  if(threadIdx.x<24){
   double z=0;for(int k=0;k<8;k++)z+=rows[threadIdx.x][k];
   if(z!=0)atomicAdd(out+threadIdx.x,z);
  }
 }
#endif
}
int main(int argc,char **av){
 if(argc!=11)return 1;
 int N=atoi(av[1]);if(N<5||N>125)return 3;int n=2*N+1,n2=n*n,D=n*n2;
 double h=atof(av[2]),dt=atof(av[3]),T=atof(av[4]),stretch=atof(av[5]),layer=atof(av[6]),drag=atof(av[7]);int bc=atoi(av[8]);int rotate=atoi(av[9]);double eps=atof(av[10]);
 if(N<5||h<=0||dt<=0||T<0||stretch<=0||layer>=N*h||layer<=100||N*h<=100+2*h||drag<0||N>252||round(50/dt)<1||fabs(round(50/dt)*dt-50)>1e-8)return 3;
 int ids[125][5];double seed[2][2][125];
 FILE *file=fopen("init.bin","rb");if(!file||fread(ids,sizeof(ids),1,file)!=1||fread(seed,sizeof(seed),1,file)!=1)return 2;
 vector<double> a((size_t)D*C),b(a.size()),g(D),wt(D),rr(D),ell(D),src(D),mask(D),inv(D),lamb(D);
 auto time0=chrono::steady_clock::now();
 auto pos=[&](int i,int j,int k){return i*n2+j*n+k;};
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<n;k++){
  int p=pos(i,j,k);
  double x=(i-N)*h,y=(j-N)*h,z=(k-N)*h,r=sqrt(x*x+y*y+z*z);
  // R=Rz(.43) Ry(-.71) Rx(.28) applied to spatial coordinates.
  auto plane=[](double &u,double &v,double t){double q=u*cos(t)-v*sin(t);v=u*sin(t)+v*cos(t);u=q;};
  double a1=x,a2=y,a3=z;
  if(rotate){plane(a2,a3,.28);plane(a3,a1,-.71);plane(a1,a2,.43);}
  double e=a1*a1/pow(stretch,2)+a2*a2*pow(stretch,2)+a3*a3;
  rr[p]=r;wt[p]=(i&&i<2*N?1.:.5)*(j&&j<2*N?1.:.5)*(k&&k<2*N?1.:.5)*h*h*h;
  ell[p]=(x*x-y*y);src[p]=-exp(-r*r/(2*35.*35.))/(35.*35.);
  double f1=exp(-e/(2*70.*70.))+eps*(x-2*y+3*z)/(sqrt(14.)*35.)*exp(-r*r/(2*35.*35.)),f2=exp(-r*r/288.);
  for(int c=0;c<C;c++){
   if(C==1)continue;
   a[c*D+p]=seed[0][0][c]*f1+seed[1][0][c]*f2;
   b[c*D+p]=seed[0][1][c]*f1+seed[1][1][c]*f2;
  }
  int nb=(i==0||i==2*N)+(j==0||j==2*N)+(k==0||k==2*N);
  double eta=bc?2.*nb*N/max(r,1.):0;
  double sponge=drag*pow(max(0.,(max({abs(x),abs(y),abs(z)})-layer)/(N*h-layer)),3);
  g[p]=sponge+eta;mask[p]=eta/max(r,1.);
  inv[p]=1/(1+.5*dt*g[p]);lamb[p]=1-.5*dt*g[p];
 }
 if(C!=125||D>17000000)return 4;
 double *x,*y,*aux,*out;
#ifdef CPU
 for(int row=0;row<125;row++)copy(ids[row],ids[row]+5,edges[row]);
 vector<double> buf(7*D),output(24);aux=buf.data();out=output.data();x=a.data();y=b.data();
 int z=0;for(auto field:{&g,&wt,&rr,&ell,&mask,&inv,&lamb}){copy(field->begin(),field->end(),aux+D*z++);}
#else
 size_t bytes=a.size()*sizeof(double);
 CUDA(cudaMalloc(&x,bytes));CUDA(cudaMalloc(&y,bytes));CUDA(cudaMalloc(&aux,7*D*8));CUDA(cudaMalloc(&out,24*sizeof(double)));
 CUDA(cudaMemcpyToSymbol(edges,ids,sizeof(ids)));
 CUDA(cudaMemcpy(x,a.data(),bytes,cudaMemcpyHostToDevice));CUDA(cudaMemcpy(y,b.data(),bytes,cudaMemcpyHostToDevice));
 int z=0;for(auto field:{&g,&wt,&rr,&ell,&mask,&inv,&lamb}){CUDA(cudaMemcpy(aux+D*z++,field->data(),D*8,cudaMemcpyHostToDevice));}
 dim3 blocks((D+255)/256,C);
#endif
 int every=round(50/dt);
 for(int it=0;it<=round(T/dt);it++){
  bool read=it%every==0;
  double v[24]={};
#ifdef CPU
  if(read)step<true>(x,y,N,h,dt,it,aux,v);
  else step<false>(x,y,N,h,dt,it,aux,v);
#else
  if(read){
   CUDA(cudaMemset(out,0,sizeof(v)));
   step<true><<<blocks,256>>>(x,y,N,h,dt,it,aux,out);
   CUDA(cudaMemcpy(v,out,sizeof(v),cudaMemcpyDeviceToHost));
  }else step<false><<<blocks,256>>>(x,y,N,h,dt,it,aux,out);
#endif
  if(read){
   for(double q:v)if(!isfinite(q))return 5;
   auto f=[](double y){printf("%.13g ",y);};
   f(it*dt);f(v[0]);f(v[1]);f(v[2]);f(v[3]);f(v[4]);f(v[5]/max(v[6],1e-30));f(sqrt(max(0.,v[7]-v[3]*v[3])));
   double E=max(v[1],1e-30);
   for(int j=8;j<=16;j++)f(v[j]/E);
   f(v[17]/max(v[18],1e-30));
   for(int j=19;j<=21;j++)f(v[j]/max(v[2],1e-30));
   f(v[22]/E);f(v[23]);
   printf("%.7g\n",chrono::duration<double>(chrono::steady_clock::now()-time0).count());fflush(stdout);
  }
  swap(x,y);
 }
#ifndef CPU
 CUDA(cudaDeviceSynchronize());
#endif
}
