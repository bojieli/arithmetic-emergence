#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>
#include <random>
#include <vector>
#include <cstdlib>
using Z=double2;
#define CK(call) do{cudaError_t err=(call);if(err!=cudaSuccess){fprintf(stderr,"%d: %s\n",__LINE__,cudaGetErrorString(err));exit(1);}}while(0)
__device__ Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
__device__ Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
__device__ Z operator*(Z a,Z b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
__device__ Z operator*(Z a,double b){return {a.x*b,a.y*b};}
__device__ Z conjz(Z a){return {a.x,-a.y};}
__constant__ double lam[102];
__device__ Z get(const Z*x,int j,int K,double inv){
 if(!j)return {1.+x[0].x*inv,0};
 return (j>K?conjz(x[2*K+1-j]):x[j])*inv;
}
__global__ void torque(const Z*a,Z*g,double*u,int K,int R){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=R*(K+1))return;
 int j=i%(K+1),r=i/(K+1),n=2*K+1;
 i+=blockIdx.y*R*(K+1);
 if(!j||!r||r>=R-2){g[i]={};u[i]=0;return;}
 double inv=1./r;const Z*x=a+i-j;
 Z p={},q={};
 for(int k=j-K;k<=K;k++)p=p+get(x,k<0?k+n:k,K,inv)*get(x,j-k<0?j-k+n:j-k,K,inv);
 for(int k=K+1-j;k<=K;k++)q=q+get(x,k,K,inv)*get(x,n-j-k,K,inv);
 g[i]=(p+conjz(q))*lam[j];u[i]=-.25*n*r*r*lam[j]*(p*q).y;
}
__global__ void evolve(const Z*a,Z*b,const Z*g,int K,int R,double dt,int first,double ih2){
 int i=blockIdx.x*blockDim.x+threadIdx.x,w=K+1;
 if(i>=R*w)return;
 int j=i%w,r=i/w,n=2*K+1;
 if(!r||r>=R-2)return;
 i+=blockIdx.y*R*w;
 double inv=1./r;Z f={};
 for(int k=1;k<=K;k++){
  Z l=g[i-j+k];
  f=f+l*get(a+i-j,j<k?j-k+n:j-k,K,inv)+conjz(l)*get(a+i-j,j+k,K,inv);
 }
 Z z=a[i],lap=((a[i-w]+a[i+w])*16.-z*30.-a[i+2*w]-(r==1?z*(-1.):a[i-2*w]))*(1./12);
 Z acc=lap*ih2-f*(.5*r);
 Z next=first?z+(b[i]+acc*(.5*dt))*dt:z*2.-b[i]+acc*(dt*dt);
 if(!j)next.y=0;b[i]=next;
}
__global__ void sum(const double*u,double*tot,double*peak,int L,double dt){
 __shared__ double x[256];int j=threadIdx.x,h=blockIdx.x;double v=0;
 for(int i=j;i<L;i+=256)v+=u[L*h+i];
 x[j]=v;__syncthreads();
 for(int d=128;d;d/=2){if(j<d)x[j]+=x[j+d];__syncthreads();}
 if(!j){double t=tot[h]+dt*x[0];tot[h]=t;peak[h]=isfinite(t)&&isfinite(peak[h])?fmax(peak[h],fabs(t)):NAN;}
}
int main(int argc,char**argv){
 double dr=atof(argv[4]); int N=atoi(argv[1]),K=N/2,T=atoi(argv[2]),R=lround((T+1100)/dr)+1,B=4,L=R*(K+1);double dt=atof(argv[3]);
 double m[102]={};for(int j=1;j<=K;j++)m[j]=(5-sqrt(5.))/16*pow(sin(M_PI*j/N)/sin(M_PI/N),2);
 CK(cudaMemcpyToSymbol(lam,m,sizeof(m)));
 int divs[4]={1,2,1,2}; double width=70,kappa=atof(argv[5]);
 std::vector<Z> x(B*L),v(B*L);double init[4]={},pk[4],signed_total[4];
 for(int h=0;h<B;h++){
  double A=.009208151015845567/divs[h];
  for(int r=1;r<R-2;r++){
   int i=h*L+r*(K+1)+1;double f=A*.5*r*exp(-.5*r*r*dr*dr/(width*width));
   double phase=(h<2?-1.:1.)*kappa*.5*r*r*dr*dr/(width*width);
   x[i]={f*cos(phase),f*sin(phase)};
   v[i]={sqrt(m[1])*x[i].y,-sqrt(m[1])*x[i].x};init[h]+=sqrt(m[1])*f*f;
  }
 }
 Z *a,*b,*g;double *u,*tot,*peak;size_t bytes=x.size()*sizeof(Z);
 CK(cudaMalloc(&a,bytes));CK(cudaMalloc(&b,bytes));CK(cudaMalloc(&g,bytes));CK(cudaMalloc(&u,bytes/2));CK(cudaMalloc(&tot,sizeof(pk)));CK(cudaMalloc(&peak,sizeof(pk)));
 CK(cudaMemcpy(a,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(b,v.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemset(tot,0,sizeof(pk)));CK(cudaMemset(peak,0,sizeof(pk)));
 dim3 grid((L+127)/128,B);
 for(int t=0;t<=lround(T/dt);t++){
  torque<<<grid,128>>>(a,g,u,K,R);
  if(t)sum<<<B,256>>>(u,tot,peak,L,dt);

  if(t%lround(5/dt)==0){
   CK(cudaMemcpy(pk,peak,sizeof(pk),cudaMemcpyDeviceToHost));
   CK(cudaMemcpy(signed_total,tot,sizeof(pk),cudaMemcpyDeviceToHost));
   CK(cudaMemcpy(x.data(),a,bytes,cudaMemcpyDeviceToHost));
   for(int h=0;h<B;h++){
    double total=0,extra=0,upper=0,top=0,maxamp=0;
    std::vector<double> accum(R);
    for(int r=1;r<R-2;r++){
     double local=0;
     for(int j=1;j<=K;j++){
      Z z=x[h*L+r*(K+1)+j]; double y=z.x*z.x+z.y*z.y;
      local+=y;if(j>1)extra+=y;if(j>K/2)upper+=y;if(j==K)top+=y;
     }
     maxamp=fmax(maxamp,2*sqrt(local)/r);
     total+=local;accum[r]=total;
    }
    if(!(total>0)||!isfinite(total)||!isfinite(pk[h]))return 2;
    int i=1;while(accum[i]<total*.5)i++;
    double radius=dr*(i-.5+(total*.5-accum[i-1])/(accum[i]-accum[i-1]));
    printf("%d %d %.8g %.8g %.8g %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n",N,int(round(t*dt)),dt,dr,kappa,h,pk[h]/init[h],signed_total[h]/init[h],maxamp,radius,extra/total,upper/total,top/total,total*dr*dr*dr);
   }
   fflush(stdout);
  }
  evolve<<<grid,128>>>(a,b,g,K,R,dt,t==0,1./(dr*dr));std::swap(a,b);
 }
}
