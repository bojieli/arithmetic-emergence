#include <cuda_runtime.h>
#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
using namespace std;
#define OK(x) do{auto rc=x;if(rc!=cudaSuccess){cerr<<cudaGetErrorString(rc)<<" line "<<__LINE__<<endl;exit(3);}}while(0)
constexpr double pi=3.141592653589793,K0=.20890894205034952,C=12*(1+K0),gamma0=.001;
struct Mode{double q,v,a,b,cell[5];};
struct Config{int M,W,n,full,mirror,test;double width,amp,phi,drive,v,K,H,h,filter;Mode modes[2];};
using Z=double4;
__device__ Z add(Z a,Z b){return {a.x+b.x,a.y+b.y,a.z+b.z,a.w+b.w};}
__device__ Z sub(Z a,Z b){return {a.x-b.x,a.y-b.y,a.z-b.z,a.w-b.w};}
__device__ Z mul(double t,Z a){return {t*a.x,t*a.y,t*a.z,t*a.w};}
__device__ double norm(Z a){return a.x*a.x+a.y*a.y+a.z*a.z+a.w*a.w;}
__device__ int wrap(int p,int m){return p<0?p+m:p>=m?p-m:p;}
__device__ int neighbor(int i,int x,int w,int d,int j,int M,int W){
 return j<2?i-x+wrap(x+(j==0?d:-d),M):x+M*wrap(w+(j==2?d:-d),W);
}
__device__ double profileF(Config c,int x){double v=(2*pi/c.M)*x;return cos(v)+c.mirror*sin(v);}
__device__ double lap(Config c,const double *a,int i,int x,int w){
 double u=a[i],tot=0;
 #pragma unroll
 for(int d=1;d<=5;d+=4){
   double sum=0;
   #pragma unroll
   for(int j=0;j<4;j++)sum+=u-a[neighbor(i,x,w,d,j,c.M,c.W)];
   tot+=(d==1?c.K:c.H)*sum;
 }
 return tot;
}
__device__ double maxblock(double a){
 __shared__ double t[8];int b=threadIdx.x;
 for(int j=16;j>0;j>>=1)a=fmax(a,__shfl_down_sync(0xffffffff,a,j));
 if((b%32)==0)t[b/32]=a;
 __syncthreads();
 double u=b<8?t[b]:0.;
 if(b<32)for(int j=16;j>0;j>>=1)u=fmax(u,__shfl_down_sync(0xffffffff,u,j));
 __syncthreads();return u;
}
__device__ double sumblock(double a){
 __shared__ double t[8];int b=threadIdx.x;
 for(int j=16;j>0;j>>=1)a+=__shfl_down_sync(0xffffffff,a,j);
 if((b%32)==0)t[b/32]=a;
 __syncthreads();
 double u=b<8?t[b]:0.;
 if(b<32)for(int j=16;j>0;j>>=1)u+=__shfl_down_sync(0xffffffff,u,j);
 __syncthreads();return u;
}
__device__ double nonlinear(double s){return s/sqrt(1.+s*s);}
__device__ double deriv(double s){double r=1./sqrt(1.+s*s);return r*r*r;}
__device__ double fifth(double s){return s*s*s*s*s;}
__global__ void initial(Config c,Z*u,Z*p,double*m,double*prev){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;double X=c.h*min(x,c.M-x),W=c.h*(w>c.W/2?w-c.W:w);
 m[i]=prev[i]=0.;
 if(c.test){
  m[i]=.02*cos(.13*i);prev[i]=.025*sin(.11*i);
  u[i]={.017*cos(.21*i),.021*sin(.24*i),.013*sin(.4*i),.03*cos(.103*i)};
  p[i]={.011*cos(.12*i),.022*sin(.18*i),.015*sin(.5*i),.02*cos(.067*i)};
  return;
 }
 double a[4],b[4];
 for(int j=0;j<2;j++){
  Mode z=c.modes[j];
  double g=c.amp*z.cell[x%5],v=W+c.h*z.v,s=c.width*c.width,co=cos(W*z.q),si=sin(W*z.q);
  double d=g*exp(-.5*(X*X+W*W)/s),e=g*exp(-.5*(X*X+v*v)/s);
  a[2*j]=d*co;a[2*j+1]=d*si;
  b[2*j]=e*(z.a*co-z.b*si);b[2*j+1]=e*(z.a*si+z.b*co);
 }
 u[i]={a[0],a[1],a[2],a[3]};p[i]={b[0],b[1],b[2],b[3]};
}
// m is the ordinary residual after subtracting the prescribed source-only solution.
__global__ void fields(Config c,double e,const double*m,const Z*u,Z*s,unsigned long long*peaks){
 int i=blockIdx.x*256+threadIdx.x;
 double bound=0.,drift=0.;
 if(i<c.M*c.W){
  int x=i%c.M,w=i/c.M;
  double field=c.drive*e*profileF(c,x),a=field*c.filter,b=m[i]+a-lap(c,m,i,x,w)/C;
  s[i]={b,nonlinear(b),a,nonlinear(a)};
  Z z=u[i];
  bound=abs(m[i]+field)+sqrt(z.x*z.x+z.y*z.y)+sqrt(z.z*z.z+z.w*z.w);
  drift=abs(m[i]);
  if(!isfinite(bound)||!isfinite(b))bound=1.e100;
 }
 double a=maxblock(bound),b=maxblock(drift);
 if(!threadIdx.x){atomicMax(peaks,(unsigned long long)__double_as_longlong(a));atomicMax(peaks+1,(unsigned long long)__double_as_longlong(b));}
}
template<bool full> __global__ void advance(Config c,double f,const Z*u,Z*p,const Z*s,double*force){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;
 Z v=u[i],a=s[i];
 double r1=c.K*(2-2*cos(2*pi*(x%5)/5)),r2=c.K*(2-2*cos(4*pi*(x%5)/5));
 Z yl={r1*v.x,r1*v.y,r2*v.z,r2*v.w};
 Z L=yl,B=mul(2*a.y,yl);
 double M=.5*(r1*(v.x*v.x+v.y*v.y)+r2*(v.z*v.z+v.w*v.w)),M0=0,ord=0;
 #pragma unroll
 for(int h=0;h<3;h++){
  int d=h==0?1:h==1?5:4;
  if(full && h==2)continue;
  double l=h==0?c.K:h==1?c.H:0.,z=full?l:(h==0?.8*c.K:h==2?.2*c.K:0.);
  #pragma unroll
  for(int j=0;j<4;j++){
   int t=neighbor(i,x,w,d,j,c.M,c.W);
   Z dif=sub(v,u[t]);
   if(h<2)L=add(L,mul(l,dif));
   if(full||h!=1){
    Z b=s[t];double delta=a.x-b.x,base=a.z-b.z;
    B=add(B,mul(z*(a.y+b.y),dif));
    ord+=z*((a.y+b.y)*delta-(a.w+b.w)*base);
    M+=.5*z*(delta*delta+.5*norm(dif));M0+=.5*z*base*base;
   }
  }
 }
 double eps=1./c.n;
 force[i]=gamma0*(deriv(a.x)*M-deriv(a.z)*M0+ord)-eps*eps*eps*eps*(fifth(a.x)-fifth(a.z));
 p[i]=add(sub(mul(2.,v),p[i]),mul(.04,add(sub(mul(f,v),L),mul(gamma0,B))));
}
__global__ void neutral(Config c,double f,const double*m,double*prev,const double*force){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;
 double a=f*m[i]-lap(c,m,i,x,w)+force[i]-lap(c,force,i,x,w)/C;
 prev[i]=2*m[i]-prev[i]+.04*a;
}
struct Row{double a[24];};
__global__ void readout(Config c,int tick,const Z*u,const Z*p,const double*m,Row*part){
 int i=blockIdx.x*256+threadIdx.x;
 Row row={};
 if(i<c.M*c.W){
  int x=i%c.M,w=i/c.M;
  Z z=u[i],v=p[i],bx=mul(.5*c.n,sub(u[neighbor(i,x,w,5,0,c.M,c.W)],u[neighbor(i,x,w,5,1,c.M,c.W)]));
  double X=c.h*min(x,c.M-x),W=c.h*remainder(w-c.v*tick,double(c.W));
  double g=exp(-.5*(X*X+W*W)/(c.width*c.width)),co=cos(2*pi*x/c.M),si=sin(2*pi*x/c.M);
  double cw=cos(2*pi*w/c.W),sw=sin(2*pi*w/c.W);
  for(int j=0;j<2;j++){
   double a=j?z.z:z.x,b=j?z.w:z.y,r=j?v.z:v.x,d=j?v.w:v.y;
   double action=(a*d-b*r)/c.h,px=((j?bx.z:bx.x)*r+(j?bx.w:bx.y)*d)/c.h;
   double k=c.modes[j].q,cs=cos(k*W),ss=sin(k*W),wt=g*c.modes[j].cell[x%5];
   double*t=row.a+j*12;
   t[0]=action;t[1]=action*co;t[2]=action*si;t[3]=action*cw;t[4]=action*sw;
   t[5]=px;t[6]=wt*(a*cs+b*ss);t[7]=wt*(b*cs-a*ss);
   t[8]=action*m[i];t[9]=a*a+b*b;t[10]=t[9]*co;t[11]=t[9]*si;
  }
 }
 for(int j=0;j<24;j++){double y=sumblock(row.a[j]);if(!threadIdx.x)part[blockIdx.x].a[j]=y;}
}
__global__ void collapse(int n,const Row*part,Row*out){
 for(int j=0;j<24;j++){
  double p=0;
  for(int k=threadIdx.x;k<n;k+=256)p+=part[k].a[j];
  double y=sumblock(p);if(!threadIdx.x)out->a[j]=y;
 }
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 double f[4],e[4];
 for(double&x:f)cin>>x;for(double&x:e)cin>>x;
 int id,T;
 Config c;
 while(cin>>id>>c.n>>c.M>>c.W>>T>>c.full>>c.mirror>>c.test>>c.width>>c.amp>>c.drive>>c.v){
  for(auto&r:c.modes){cin>>r.q>>r.v>>r.a>>r.b;for(double&t:r.cell)cin>>t;}
  int N=c.M*c.W,nb=(N+255)/256;
  c.K=K0/(c.n*c.n);c.H=1+K0-c.K;c.h=.2/c.n;
  c.filter=1-(4*c.K*pow(sin(pi/c.M),2)+4*c.H*pow(sin(5*pi/c.M),2))/C;
  Z *u,*p,*s;double*m,*prev,*force;Row *part,*out;
  unsigned long long*peaks;
  for(Z**x:{&u,&p,&s})OK(cudaMalloc(x,sizeof(Z)*N));
  for(double**x:{&m,&prev,&force})OK(cudaMalloc(x,8ULL*N));
  OK(cudaMalloc(&peaks,16));OK(cudaMemset(peaks,0,16));
  OK(cudaMalloc(&part,sizeof(Row)*nb));OK(cudaMalloc(&out,sizeof(Row)*(T+1)));
  initial<<<nb,256>>>(c,u,p,m,prev);
  int final=c.test?1:T*4*c.n;
  for(int t=0;t<=final;t++){
   fields<<<nb,256>>>(c,e[t%4],m,u,s,peaks);
   if(!c.test&&t%(4*c.n)==0){
    readout<<<nb,256>>>(c,t,u,p,m,part);collapse<<<1,256>>>(nb,part,out+t/(4*c.n));
   }
   if(t==final)break;
   if(c.full)advance<true><<<nb,256>>>(c,f[t%4],u,p,s,force);
   else advance<false><<<nb,256>>>(c,f[t%4],u,p,s,force);
   neutral<<<nb,256>>>(c,f[t%4],m,prev,force);
   swap(u,p);swap(m,prev);
  }
  if(c.test){
   vector<Z> z(N);vector<double> y(N);
   OK(cudaMemcpy(z.data(),u,N*sizeof(Z),cudaMemcpyDeviceToHost));OK(cudaMemcpy(y.data(),m,N*8ULL,cudaMemcpyDeviceToHost));
   for(int j=0;j<N;j++)cout<<id<<" "<<j<<" "<<y[j]<<" "<<z[j].x<<" "<<z[j].y<<" "<<z[j].z<<" "<<z[j].w<<"\n";
  }else{
   vector<Row> z(T+1);double y[2];
   OK(cudaMemcpy(z.data(),out,(T+1)*sizeof(Row),cudaMemcpyDeviceToHost));OK(cudaMemcpy(y,peaks,16,cudaMemcpyDeviceToHost));
   for(int i=0;i<=T;i++){cout<<id<<" "<<i<<" "<<y[0]<<" "<<y[1];for(double t:z[i].a)cout<<" "<<t;cout<<"\n";}
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());cout.flush();cerr<<id<<" done\n";
  for(void*x:{(void*)u,(void*)p,(void*)s,(void*)m,(void*)prev,(void*)force,(void*)part,(void*)out,(void*)peaks})OK(cudaFree(x));
 }
}
