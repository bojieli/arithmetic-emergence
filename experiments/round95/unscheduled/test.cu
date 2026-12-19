#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
constexpr double h=.19671567867310397,A=84.7944954564049,B=35.207678554106884;
constexpr int n=BOX,H=n/2,m=H+1,L=m*m*m,D=n*n*5,K=m*D,T=2448+24576-48;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__constant__ double C[50],S[50];
__device__ int fold(int x){return x<0?-x:x>H?n-x:x;}
__device__ int wrap(int x){return (x+n)%n;}
__device__ double force(double s,int*bad){
 double a=copysign(fabs(s)>60.?A:B,s),e=s-a;
 if(fabs(e)>2)atomicExch(bad,1);
 return s*(.1*log(s*s)-1)-(fabs(a)<60.?1.9932388495541742*.1*e*e/a:0.);
}
__global__ void rest(const double*q,double*p,const double*d,double level,int*bad){
 int i=blockIdx.x*256+threadIdx.x;if(i>=L)return;
 int x=i%m,y=i/m%m,w=i/(m*m);
 double u=q[i],acc=force(u,bad),S0=0;
 for(int j=1;j<=5;j+=4){
  double v=0;
  for(int r=-j;r<=j;r+=2*j){
   v+=q[i+fold(x+r)-x]-u;
   v+=q[i+m*(fold(y+r)-y)]-u;
   v+=q[i+m*m*(fold(w+r)-w)]-u;
  }
  S0+=v*(j==1?.25:1.);
 }
 p[i]=2*u-p[i]+h*h*(S0+acc+level*d[i]);
}
__global__ void init(const double*Q,const double*P,double*q,double*p,int b){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n,z=i%5;
 int j=fold(x)+m*(fold(y)+m*w);
 p[i]=P[j];q[i]=Q[j]+(b<0?0:.02*C[10*((z+5000-b*y)%5)]);
}
__global__ void addA(double*u,int a){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n;
 u[i]+=.2*C[2*((5*a*x+y)%25)]*((x+y+w)%2?-1:1);
}
__global__ void step(const double*u,double*p,const double*drive,int*bad){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n,z=i%5;
 double s=u[i],d=0;
 for(int r=-1;r<=1;r+=2){
  d+=.25*(u[i+5*n*(wrap(x+r)-x)]-s);
  d+=.25*(u[i+5*(wrap(y+r)-y)+(z+4000+r*x)%5-z]-s);
  d+=.25*(u[i+D*(fold(w+r)-w)]-s);
  d+=u[i+5*n*(wrap(x+5*r)-x)]-s;
  d+=u[i+5*(wrap(y+5*r)-y)]-s;
  d+=u[i+D*(fold(w+5*r)-w)]-s;
 }
 p[i]=2*s-p[i]+h*h*(d+force(s,bad)+drive[fold(x)+m*(fold(y)+m*w)]);
}
__device__ double sample(double v){return nearbyint(v*4194304.)/4194304.;}
__global__ void observe(const double*u,double*out){
 int i=blockIdx.x*128+threadIdx.x;
 if(i<366){
  int j=i/122,k=i%122;
  double iso=0;
  for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++)for(int dw=-1;dw<=1;dw++){
   double v=0;
   int q=fold(k+dw)*D+5*(wrap((j?k:0)+dx)*n+wrap((j==2?k:0)+dy));
   for(int z=0;z<5;z++)v+=sample(u[q+z]);
   iso+=(dx?1:2)*(dy?1:2)*(dw?1:2)*v/320.;
  }
  out[i]=iso;
 }
 if(i<61){
  double re=0,im=0;
  for(int j=-5;j<5;j++){
   double val=0;
   for(int x=-5;x<5;x++)for(int z=0;z<5;z++)val+=C[z*10]*sample(u[D*(i+30)+5*(wrap(x)*n+wrap(5*j))+z]);
   re+=val*C[10*((j+5)%5)];im-=val*S[10*((j+5)%5)];
  }
  out[366+2*i]=re/500;out[367+2*i]=im/500;
 }
}
__global__ void addB(double*u,int b){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int y=i/5%n,z=i%5;
 u[i]+=.02*C[10*((z+5000-b*y)%5)];
}
int main(){
 double c[50],s[50];for(int i=0;i<50;i++){c[i]=cos(2*M_PI*i/50);s[i]=sin(2*M_PI*i/50);}
 OK(cudaMemcpyToSymbol(C,c,sizeof(c)));OK(cudaMemcpyToSymbol(S,s,sizeof(s)));
 int *bad;OK(cudaMalloc(&bad,4));
 double *P,*Q,*p,*q,*src,*out;
 for(double**v:{&P,&Q,&src})OK(cudaMalloc(v,8ULL*L));
 for(double**v:{&p,&q})OK(cudaMalloc(v,8ULL*K));
 vector<double>a(L),g(L),f(L),data(488*81);
 OK(cudaMalloc(&out,data.size()*8));double norm=0,shell=0;
 for(int i=0;i<L;i++){
  int x=i%m,y=i/m%m,w=i/(m*m),r=x*x+y*y+w*w;
  if(r<=1600)g[i]=exp(-.04*r/(2*1.6*1.6));
  if(140*140<r&&r<180*180)f[i]=pow(sin(M_PI*(sqrt(r)-140)/40),4);
  norm+=.008*g[i]*(x?2:1)*(y?2:1)*(w?2:1);
  shell+=.008*f[i]*(x?2:1)*(y?2:1)*(w?2:1);
 }
 for(int i=0;i<L;i++)g[i]=g[i]/norm-f[i]/shell;
 OK(cudaMemcpy(src,g.data(),L*8ULL,cudaMemcpyHostToDevice));
 for(int ppm:{OFFSET}){
  for(int i=0;i<L;i++)a[i]=((i%m+i/m%m+i/(m*m))%2?-A:A)*(1.+1e-6*ppm);
  for(double*v:{P,Q})OK(cudaMemcpy(v,a.data(),L*8ULL,cudaMemcpyHostToDevice));
  OK(cudaMemset(bad,0,4));
  for(int t=0;t<T;t++){
   double level=t>=2448?1:.5-.5*cos(M_PI*t/2448);
   rest<<<(L+255)/256,256>>>(Q,P,src,level,bad);swap(P,Q);
  }
  unsigned rng=907311;
  for(int shift=0;shift<8;shift++)for(int ia=-1;ia<5;ia++)for(int ib=-1;ib<5;ib++){
   rng=1664525*rng+1013904223;
   int start=8+shift+8*((rng>>16)%3);
   init<<<(K+255)/256,256>>>(Q,P,q,p,-1);
   for(int t=0;t<81;t++){
    if(t==start&&ib>=0)addB<<<(K+255)/256,256>>>(q,ib);
    if(t==start+2&&ia>=0)addA<<<(K+255)/256,256>>>(q,ia);
    step<<<(K+255)/256,256>>>(q,p,src,bad);swap(q,p);
    observe<<<3,128>>>(q,out+488*t);
   }
   OK(cudaMemcpy(data.data(),out,data.size()*8,cudaMemcpyDeviceToHost));
   int flag;OK(cudaMemcpy(&flag,bad,4,cudaMemcpyDeviceToHost));
   fprintf(stderr,"run %d %d %d %d %d\n",ppm,ia,ib,start,flag);
   fwrite(data.data(),8,data.size(),stdout);fflush(stdout);
  }
 }
}
