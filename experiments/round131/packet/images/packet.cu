#include <cuda_runtime.h>
#include <cstdio>
#include <iostream>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
#define OK(x) do{auto _e=(x); if(_e!=cudaSuccess){fprintf(stderr,"%s line %d\n",cudaGetErrorString(_e),__LINE__);exit(2);}}while(0)
constexpr double K=.20890894205034952,C=12*(1+K),pi=3.14159265358979323846,dt=.2;
using Z=double2;
__device__ __forceinline__ Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
__device__ __forceinline__ Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
__device__ __forceinline__ Z operator*(double a,Z b){return {a*b.x,a*b.y};}
__device__ __forceinline__ Z operator*(Z a,Z b){return {a.x*b.x-a.y*b.y,a.y*b.x+a.x*b.y};}
__device__ __forceinline__ Z bar(Z a){return {a.x,-a.y};}
__device__ __forceinline__ double norm2(Z a){return a.x*a.x+a.y*a.y;}
__device__ __forceinline__ Z tw(int x){
 constexpr double a=.30901699437494745,b=.9510565162951535,c=-.8090169943749475,d=.5877852522924731;
 return {x==0?1.:x==1||x==4?a:c,x==0?0.:x==1?b:x==4?-b:x==2?d:-d};
}
struct Config{int m,n,N,steps,top,X;double g,amp,q,v,width;Z prev,cell[5];};
struct Vertex{
 int a,b,c;
 __device__ Vertex(int i,Config r){b=i%r.m;c=(i/r.m)%r.m;a=i/(r.m*r.m);}
 __device__ int off(int d,int j,Config r)const{
   int p=d==0?a:d==1?b:c,n=d==0?r.n:r.m;
   int delta=p+j>=n?j-n:p+j<0?j+n:j;
   return d==0?delta*(r.m*r.m):d==1?delta:delta*r.m;
 }
};
__device__ int signedcoord(int a,int n){return a>n/2?a-n:a;}
__global__ void init(Config r,Z*u,Z*p,int*bad){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 Vertex l(i,r);int j=signedcoord(l.a,r.n);
 double x=.2*j,y=.2*signedcoord(l.b,r.m),z=.2*signedcoord(l.c,r.m);
 double amplitude=(r.top && ((l.a+l.b+l.c)&1)?-1.:1.)*r.amp;
 Z h=Z{cos(r.q*j),sin(r.q*j)}*r.cell[(r.X?l.a:l.b)%5];
 double prev=x+.2*r.v;
 u[i]=(amplitude*exp(-(x*x+y*y+z*z)/(2*r.width*r.width)))*h;
 p[i]=(amplitude*exp(-(prev*prev+y*y+z*z)/(2*r.width*r.width)))*(h*r.prev);
 if(!(norm2(u[i])<=1 && norm2(p[i])<=1))atomicMin(bad,0);
}
__device__ double smooth(Config r,int i,const double*q){
 Vertex l(i,r);double L=0.,x=q[i];
 #pragma unroll
 for(int k=0;k<6;k++){
  int j=k<3?1:5,d=k%3;
  L+=(k<3?K:1.)*(q[i+l.off(d,j,r)]+q[i+l.off(d,-j,r)]-2*x);
 }
 return x+L/C;
}
__global__ void prepare(Config r,const double*q,Z*S){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 double x=smooth(r,i,q);S[i]=Z{x,x/sqrt(1+x*x)};
}
template<bool coupled>
__global__ void update(Config r,double f,int tick,const Z*u,Z*p,const double*q,double*h,const Z*S,double*R,int*bad){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 Vertex l(i,r);Z t=tw((r.X?l.a:l.b)%5),x=u[i],lap={},B={},s={};
 if(coupled)s=S[i];
 double M=0,J=0;
 #pragma unroll
 for(int k=0;k<(coupled?18:12);k++){
  int step=k<6?1:k<12?5:4,d=k%3,sign=k%6<3?1:-1;
  int j=i+l.off(d,sign*step,r);Z v=u[j];
  if(d==2 && step!=5)v=(sign*(step==1?1:-1)>0?t:bar(t))*v;
  Z diff=x-v;
  if(step!=4)lap=lap+(step==1?K:1.)*diff;
  if(coupled && step!=5){
    Z y=S[j];double g=K*(step==1?.8:.2),bs=g*(s.y+y.y),ds=s.x-y.x;
    M+=.5*g*(ds*ds+.5*norm2(diff));J+=bs*ds;
    B=B+bs*diff;
  }
 }
 Z force=f*x-lap;
 if(coupled)force=force+r.g*B;
 Z next=(2.*x-p[i])+.04*force;
 p[i]=next;
 if(coupled){
   double a=1/sqrt(1+s.x*s.x),s2=s.x*s.x;
   R[i]=r.g*(M*a*a*a+J)-s.x*s2*s2;
   h[i]=2*q[i]-h[i]+.04*(C*(s.x-q[i])+f*q[i]);
 }else if(!(norm2(next)<=1))atomicMin(bad,tick+1);
}
__global__ void finish(Config r,int tick,const double*R,double*h,const Z*p,int*bad){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 double x=h[i]+.04*smooth(r,i,R);
 h[i]=x;
 if(!(fabs(x)+sqrt(norm2(p[i]))<=1))atomicMin(bad,tick+1);
}
constexpr int F=30;
struct Row{double y[F];};
__device__ double reduce(double a,bool peak){
 __shared__ double s[8];int j=threadIdx.x;
 for(int k=16;k;k/=2){double v=__shfl_down_sync(0xffffffff,a,k);a=peak?fmax(a,v):a+v;}
 if(!(j%32))s[j/32]=a;
 __syncthreads();
 double b=j<8?s[j]:0.;
 if(j<32)for(int k=16;k;k/=2){double v=__shfl_down_sync(0xffffffff,b,k);b=peak?fmax(b,v):b+v;}
 __syncthreads();return b;
}
__global__ void profile(Config r,const Z*u,const Z*p,const double*q,Row*part){
 int a=blockIdx.y,j=blockIdx.x*256+threadIdx.x;
 Row row={};
 if(j<r.m*r.m){
  int i=a*r.m*r.m+j;Vertex l(i,r);
  double b=.2*signedcoord(l.b,r.m),c=.2*signedcoord(l.c,r.m),rho=b*b+c*c;
  Z x=u[i],v=p[i];double z=norm2(x),A=(bar(x)*v).y;
  double R=r.width*r.width;bool inner=rho<=4*R+1e-10;
  row.y[0]=z;row.y[1]=rho*z;row.y[2]=A;row.y[3]=inner?A:0.;
  row.y[4]=q[i];row.y[5]=q[i]*q[i];row.y[6]=inner?z:0.;
  row.y[7]=b*z;row.y[8]=c*z;row.y[9]=z*z;
  #pragma unroll
  for(int d=0;d<3;d++){
   int h=i+l.off(d,5,r);
   Z w=.5*((bar(x)*p[h])-(bar(v)*u[h]));
   row.y[10+2*d]=w.y;row.y[11+2*d]=-w.x;
  }
  row.y[16]=rho<=R+1e-10?z:0.;
  row.y[17]=rho<=R+1e-10?A:0.;
  row.y[18]=b*b*z;row.y[19]=c*c*z;
  row.y[28]=fabs(q[i])+sqrt(z);row.y[29]=fabs(q[i]);
  double cx=cos((2*pi/r.m)*l.b),y=cos((2*pi/r.m)*l.c);
  row.y[20]=z*cx;row.y[21]=z*y;row.y[22]=z*(2*cx*cx-1);row.y[23]=z*(2*y*y-1);
  int dx=min(l.b,r.m-l.b),dy=min(l.c,r.m-l.c);
  double u0=dx*4==r.m?.5:dx*4<r.m?1.:0.,v0=dy*4==r.m?.5:dy*4<r.m?1.:0.;
  row.y[24]=z*u0*v0;row.y[25]=z*(1-u0)*v0;row.y[26]=z*u0*(1-v0);row.y[27]=z*(1-u0)*(1-v0);

 }
 #pragma unroll 1
 for(int k=0;k<F;k++){
   double v=reduce(row.y[k],k>=28);
   if(threadIdx.x==0)part[a*gridDim.x+blockIdx.x].y[k]=v;
 }
}
__global__ void sumrows(Row*part,Row*out,int nb){
 int a=blockIdx.x;
 for(int k=0;k<F;k++){
  double s=0.;
  for(int j=threadIdx.x;j<nb;j+=256)s=k>=28?fmax(s,part[a*nb+j].y[k]):s+part[a*nb+j].y[k];
  double v=reduce(s,k>=28);if(threadIdx.x==0)out[a].y[k]=v;
 }
}
void observe(Config r,int t,const vector<Row>& rows){
 Row total={};double cc=0,ss=0;
 bool full=t==0||t==400||t==800||t==1600||t==3200||t==4800||t==6400||t==r.steps;
 for(int j=0;j<r.n;j++){
   const auto& y=rows[j].y;double ph=2*pi*j/r.n;
   cc+=y[0]*cos(ph);ss+=y[0]*sin(ph);
   for(int k=0;k<F;k++)total.y[k]=k>=28?max(total.y[k],y[k]):total.y[k]+y[k];
   if(full){printf("P %d %d",t,j);for(int k=0;k<7;k++)printf(" %.17g",y[k]);printf("\n");}
 }
 double center=atan2(ss,cc)*r.n/(2*pi),core=0,inside=0,z2=0,I=0,A=0;
 for(int j=0;j<r.n;j++){
   const auto&y=rows[j].y;
   double d=.2*remainder(j-center,double(r.n));
   if(fabs(d)<=2*r.width+1e-10){core+=y[3];inside+=y[6];}
   if(fabs(d)<=r.width+1e-10){I+=y[16];A+=y[17];}
   z2+=d*d*y[0];
 }
 printf("D %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g",t,.2*center,hypot(cc,ss),core,inside,z2,I,A);
 for(double v:total.y)printf(" %.17g",v);
 printf("\n");fflush(stdout);
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 1;
 Config r;
 if(!(cin>>r.m>>r.n>>r.steps>>r.top>>r.X>>r.g>>r.amp>>r.q>>r.v>>r.width>>r.prev.x>>r.prev.y))return 1;
 for(auto& z:r.cell)cin>>z.x>>z.y;
 if(r.m%10||r.n%10||1LL*r.m*r.m*r.n>2000000000)return 2;
 r.N=r.m*r.m*r.n;int blocks=(r.N+255)/256,nb=(r.m*r.m+255)/256;
 Z *u,*p,*S;double *q,*h,*R;Row*part,*out;int *bad,guard=r.steps+1;
 for(Z**x:{&u,&p,&S})OK(cudaMalloc(x,16ULL*r.N));
 for(double**x:{&q,&h,&R}){OK(cudaMalloc(x,8ULL*r.N));OK(cudaMemset(*x,0,8ULL*r.N));}
 OK(cudaMalloc(&part,sizeof(Row)*nb*r.n));OK(cudaMalloc(&out,sizeof(Row)*r.n));
 OK(cudaMalloc(&bad,4));OK(cudaMemcpy(bad,&guard,4,cudaMemcpyHostToDevice));
 init<<<blocks,256>>>(r,u,p,bad);
 vector<Row> host(r.n);
 for(int t=0;t<=r.steps;t++){
   if(t%8==0||t==r.steps||t<=2){
    OK(cudaMemcpy(&guard,bad,4,cudaMemcpyDeviceToHost));
    if(guard<=t){printf("STOP %d\n",guard);break;}
    profile<<<dim3(nb,r.n),256>>>(r,u,p,q,part);
    sumrows<<<r.n,256>>>(part,out,nb);
    OK(cudaMemcpy(host.data(),out,sizeof(Row)*r.n,cudaMemcpyDeviceToHost));
    observe(r,t,host);
   }
   if(t==r.steps)break;
   double f=.2*log(t%4==0||t%4==3?84.79318771573914:35.209983648649875)-.8;
   if(r.g!=0.){
    prepare<<<blocks,256>>>(r,q,S);
    update<true><<<blocks,256>>>(r,f,t,u,p,q,h,S,R,bad);
    finish<<<blocks,256>>>(r,t,R,h,p,bad);
   }else update<false><<<blocks,256>>>(r,f,t,u,p,q,h,S,R,bad);
   swap(u,p);swap(q,h);
 }
 OK(cudaGetLastError());OK(cudaDeviceSynchronize());
}
