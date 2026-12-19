#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <iostream>
#include <iomanip>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;
#define OK(x) do{auto t_status=(x);if(t_status!=cudaSuccess){cerr<<cudaGetErrorString(t_status)<<endl;return 1;}}while(0)
constexpr double pi=3.14159265358979323846,K=.20890894205034952,A=84.79318771573914,dt=.2;
struct Config{int m,n,steps,r; double width,q,eps,v,omega,a,b,cell[5];};
struct Row{double f[8];};
__device__ double acc(double u,double lap){
 return lap+u*(-1+.1*log(fmax(1.e-100,u*u)));
}
__device__ double V(double u){return .5*u*u*(1.1-.1*log(fmax(1.e-100,u*u)));}
__device__ double advance(double u,double p,double a){return 2*u-p+.04*a;}
__global__ void vacuum(double*B,int steps){
 B[0]=B[1]=A;
 for(int j=1;j<=steps+1;j++){
  double lap=0;
  #pragma unroll
  for(int o=0;o<12;o++)lap+=(o<6?K:1.)*(-2*B[j]);
  B[j+1]=advance(B[j],B[j-1],acc(B[j],lap));
 }
}
__global__ void init(Config c,double*u,double*p){
 int j=blockIdx.x*256+threadIdx.x,m=c.m;
 if(j>=m*m*c.n)return;
 int x=j%m,y=j/m%m,w=j/(m*m),W=w>c.n/2?w-c.n:w;
 double X=dt*(x>m/2?x-m:x),Y=dt*(y>m/2?y-m:y),z=dt*W;
 double B=(x+y+w)%2?-A:A;
 double sign=c.r<0?B/A:1.;
 double U=sign*c.eps*c.cell[x%5]*exp(-(X*X+Y*Y+z*z)/(2*c.width*c.width));
 double z0=z+dt*c.v,P=sign*c.eps*c.cell[x%5]*exp(-(X*X+Y*Y+z0*z0)/(2*c.width*c.width));
 for(int k=0;k<5;k++){
  double a=c.q*W+2*pi*k/5,s=sin(a),f=cos(a);
  u[5*j+k]=B+U*f;
  p[5*j+k]=B+P*(f*c.a-s*c.b);
 }
}
__device__ double reduce(double a){
 __shared__ double s[8];int j=threadIdx.x;
 for(int k=16;k;k/=2)a+=__shfl_down_sync(0xffffffff,a,k);
 if(!(j%32))s[j/32]=a;
 __syncthreads();
 double b=j<8?s[j]:0.;
 if(j<32)for(int k=16;k;k/=2)b+=__shfl_down_sync(0xffffffff,b,k);
 __syncthreads();
 return b;
}
template<bool sample>
__global__ void evolve(int m,int n,const double*u,double*p,const double*B,int tick,Row*parts){
 int a=m*5,b=a*m,N=n*b;
 int i=sample?blockIdx.y*b+blockIdx.x*256+threadIdx.x:blockIdx.x*256+threadIdx.x;
 bool valid=sample?blockIdx.x*256+threadIdx.x<b:i<N;
 Row r={};
 if(valid){
  int j=i/5,x=j%m,y=j/m%m,w=j/(m*m),z=i%5;
  int h=x%5;
  int offsets[12]={x==m-1?5-a:5,x?-5:a-5,(y==m-1?a-b:a)+(z+h)%5-z,(y?-a:b-a)+(z+5-h)%5-z,w==n-1?b-N:b,w?-b:N-b,
   x>=m-5?25-a:25,x<5?a-25:-25,y>=m-5?5*a-b:5*a,y<5?b-5*a:-5*a,w>=n-5?5*b-N:5*b,w<5?N-5*b:-5*b};
  double q=u[i],lap=0,db=0,cross=0,sgn=(x+y+w)%2?-1.:1.;
  double bg=sample?sgn*B[tick+1]:0;
  #pragma unroll
  for(int o=0;o<12;o++){
   double weight=o<6?K:1.,d=u[i+offsets[o]]-q;
   lap+=weight*d;
   if(sample){
    double gap=d+2*bg;
    db+=weight*gap*gap;cross-=weight*bg*gap;
   }
  }
  double next=advance(q,p[i],acc(q,lap));
  if(sample){
   double bp=sgn*B[tick],bn=sgn*B[tick+2];
   double dv=((next-bn)-(p[i]-bp))/(2*dt),vb=(bn-bp)/(2*dt);
   double positive=.5*dv*dv+.25*db;
   double dpot=V(q)-V(bg),du=q-bg;
   double signed_excess=positive+vb*dv+cross+dpot;
   double remainder=positive+dpot+acc(bg,0)*du;
   int dx=min(x,m-x),dy=min(y,m-y);
   double rho2=.04*(dx*dx+dy*dy);
   r.f[0]=positive;r.f[1]=remainder;r.f[2]=signed_excess;
   if(rho2<=256.+1.e-9){
    r.f[3]=positive;r.f[4]=remainder;r.f[5]=signed_excess;
   }
   r.f[6]=positive*rho2;r.f[7]=du*du;
  }
  p[i]=next;
 }
 if(sample){
  for(int o=0;o<8;o++){
   double f=reduce(r.f[o]);
   if(!threadIdx.x)parts[blockIdx.y*gridDim.x+blockIdx.x].f[o]=f;
  }
 }
}
struct Sums{double v[11];};
struct Sector{
 double x[5]; double r,i,m;
};
__device__ Sector sector(const double *u,int index,double bg){
 Sector s={};
 #pragma unroll
 for(int k=0;k<5;k++){
   double a=u[index+k]-bg;
   s.x[k]=a;s.m+=.2*a;
   s.r+=.4*cos(2*pi*k/5)*(u[index+k]-u[index]);
   s.i-=.4*sin(2*pi*k/5)*(u[index+k]-u[index]);
 }
 return s;
}
__device__ void add(Sums &s,Sector u,Sector p,Sector v,double f,int off,bool in,bool current){
 const Sector &a=current?p:u;
 double dot=0;
 #pragma unroll
 for(int k=0;k<5;k++)dot+=a.x[k]*v.x[k];
 s.v[off]+=f*dot;
 s.v[off+1]+=f*5*a.m*v.m;
 double pm=f*2.5*(a.r*v.r+a.i*v.i);
 s.v[off+2]+=pm;
 if(in)s.v[off+3]+=pm;
}
__global__ void measure(Config c,const double*u,const double*p,const double *B,int t,Sums*out){
 int m=c.m,n=c.n,w=blockIdx.x;
 Sums s={};
 for(int j=threadIdx.x;j<m*m;j+=256){
  int x=j%m,y=j/m,dx=min(x,m-x),dy=min(y,m-y);
  bool in=dx*dx+dy*dy<=95*95;
  int a=5*(w*m*m+j);
  double sign=(x+y+w)%2?-1.:1.;
  double bu=B[t+1]*sign,bp=B[t]*sign;
  Sector z=sector(u,a,bu),h=sector(p,a,bp);
  double J=2.5*(z.r*h.i-z.i*h.r)/dt;
  s.v[8]+=J;if(in)s.v[9]+=J;
  for(int k=0;k<5;k++)s.v[10]+=(z.x[k]-z.m)*(z.x[k]-z.m);
  #pragma unroll
  for(int l=0;l<2;l++){
   int d=l?5:1;
   for(int dir=-1;dir<=1;dir+=2){
    int b=5*(((w+n+dir*d)%n)*m*m+j);
    double f=dir/(4.*dt*d);
    add(s,z,h,sector(p,b,-bp),f,4*l,in,false);
    add(s,z,h,sector(u,b,-bu),-f,4*l,in,true);
   }
  }
 }
 for(int k=0;k<11;k++){
  double v=reduce(s.v[k]);if(!threadIdx.x)out[w].v[k]=v;
 }
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 Config c;int id;
 while(cin>>id>>c.m>>c.n>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b){
  for(double &v:c.cell)cin>>v;
  int N=5*c.m*c.m*c.n;
  Sums *out;double *u,*p,*B;
  OK(cudaMalloc(&u,8ULL*N));OK(cudaMalloc(&p,8ULL*N));
  OK(cudaMalloc(&B,8ULL*(c.steps+3)));
  OK(cudaMalloc(&out,sizeof(Sums)*c.n));
  vacuum<<<1,1>>>(B,c.steps);
  init<<<(N/5+255)/256,256>>>(c,u,p);
  vector<Sums> rows(c.n);
  for(int t=0;t<=c.steps;t++){
   if(t%8==0){
    measure<<<c.n,256>>>(c,u,p,B,t,out);
    OK(cudaMemcpy(rows.data(),out,c.n*sizeof(Sums),cudaMemcpyDeviceToHost));
    double cc=0,ss=0;
    for(int w=0;w<c.n;w++){
     cc+=cos(2*pi*w/c.n)*rows[w].v[10];ss+=sin(2*pi*w/c.n)*rows[w].v[10];
    }
    double center=c.n*atan2(ss,cc)/(2*pi);
    Sums total={};
    for(int w=0;w<c.n;w++){
     bool core=abs(.2*remainder(w-center,double(c.n)))<=19.+1.e-10;
     for(int k=0;k<11;k++)if(core||(k!=3&&k!=7&&k!=9))total.v[k]+=rows[w].v[k];
    }
    cout<<id<<" "<<t<<" "<<.2*center;
    for(double x:total.v)cout<<" "<<.008*x;
    cout<<"\n";
   }
   if(t<c.steps)evolve<false><<<(N+255)/256,256>>>(c.m,c.n,u,p,B,t,nullptr);
   swap(u,p);
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());
  cerr<<id<<" completed\n";cout.flush();
  for(double*v:{u,p,B})OK(cudaFree(v));
  OK(cudaFree(out));
 }
}
