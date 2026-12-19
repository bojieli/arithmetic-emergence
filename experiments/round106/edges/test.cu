#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
constexpr double h=.19671567867310397,A=84.7944954564049,B=35.207678554106884;
constexpr int n=BOX,H=n/2,m=H+1,L=m*m*m,X=SIDE,Y=SIDE,W=SIDE,D=X*Y*5,T=2448+24576-48;
constexpr unsigned K=1u*W*D;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__constant__ double C[50],S[50];
__device__ int fold(int x){x=abs(x)%n;return x>H?n-x:x;}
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
__device__ int periodic(int x,int n){return x<0?x+n:x>=n?x-n:x;}
__device__ int site(int x,int y,int w,int z){
 return (w+W/2)*D+5*((x+X/2)*Y+(y+Y/2))+z;
}
__global__ void init(const double*Q,const double*P,double*q,double*p,int b,int center){
 unsigned i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=int(i/D)-W/2,y=int(i/5%Y)-Y/2,x=int(i/(5*Y)%X)-X/2,z=i%5;
 int j=fold(x+center)+m*(fold(y)+m*fold(w));
 p[i]=P[j];q[i]=Q[j];
 if(w==-SEP&&abs(x)<=WIDTH&&abs(y)<=HEIGHT&&b>=0)q[i]+=.05*C[10*((z+5000-b*y)%5)];
}
__global__ void addA(double*u,int a){
 int i=blockIdx.x*256+threadIdx.x;if(i>=D)return;
 int y=i/5%Y-Y/2,x=i/(5*Y)-X/2;
 if(abs(x)<=135&&abs(y)<=155)u[i+(W/2+SEP)*D]+=.80*C[2*((5*a*x+y+5000)%25)]*(((x+y+SEP)&1)?-1:1);
}
__global__ void step(const double*u,double*p,const double*drive,int*bad,int center,int tick){
 unsigned i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%Y,x=i/(5*Y)%X,z=i%5;
 double s=u[i],d=0;
 for(int r=-1;r<=1;r+=2){
  d+=.25*(u[i+5*Y*(periodic(x+r,X)-x)]-s);
  d+=.25*(u[i+5*(periodic(y+r,Y)-y)+(z+4000+r*x)%5-z]-s);
  d+=.25*(u[i+unsigned(D)*(periodic(w+r,W)-w)]-s);
  d+=u[i+5*Y*(periodic(x+5*r,X)-x)]-s;
  d+=u[i+5*(periodic(y+5*r,Y)-y)]-s;
  d+=u[i+unsigned(D)*(periodic(w+5*r,W)-w)]-s;
 }
 int xx=x-X/2,yy=y-Y/2,ww=w-W/2;
 int site=fold(xx+center)+m*(fold(yy)+m*fold(ww));
 p[i]=2*s-p[i]+h*h*(d+force(s,bad)+drive[site]);
}
__device__ double sample(double v){return v;}
__global__ void observe(const double*u,double*out){
 int i=blockIdx.x*128+threadIdx.x;
 if(i<500)out[i]=sample(u[site((i/5)%10-5,5*(i/50-5),0,i%5)]);
 if(i<2){
  double val=0;
  for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int w=-1;w<=1;w++)for(int z=0;z<5;z++){
   val+=(x?1:2)*(y?1:2)*(w?1:2)*sample(u[site(2*i-1+x,y,w,z)])/320.;
  }
  out[500+i]=val;
 }
}
__global__ void history(const double*u,double*out){
 int i=blockIdx.x*128+threadIdx.x;
 if(i<500)out[i]=sample(u[fold(100+(i/5)%10-5)+m*fold(5*(i/50-5))]);
 if(i<2){
  double val=0;
  for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int w=-1;w<=1;w++)for(int z=0;z<5;z++){
   val+=(x?1:2)*(y?1:2)*(w?1:2)*sample(u[fold(100+2*i-1+x)+m*(fold(y)+m*fold(w))])/320.;
  }
  out[500+i]=val;
 }
}
int main(){
 double c[50],s[50];for(int i=0;i<50;i++){c[i]=cos(2*M_PI*i/50);s[i]=sin(2*M_PI*i/50);}
 OK(cudaMemcpyToSymbol(C,c,sizeof(c)));OK(cudaMemcpyToSymbol(S,s,sizeof(s)));
 int *bad;OK(cudaMalloc(&bad,4));
 int *flags;OK(cudaMalloc(&flags,232*4));
 double *P,*Q,*p,*q,*src,*out;
 for(double**v:{&P,&Q,&src})OK(cudaMalloc(v,8ULL*L));
 for(double**v:{&p,&q})OK(cudaMalloc(v,8ULL*K));
 vector<double>a(L),g(L),f(L),data(502*240);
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
  for(int j=0;j<8;j++){
   rest<<<(L+255)/256,256>>>(Q,P,src,1.,bad);swap(P,Q);
   history<<<4,128>>>(Q,out+502*j);
  }
  for(int phase=0;phase<PHASES;phase++){
   for(int center:{100}){
    if(center==0&&n!=400)continue;
    for(int ia=-1;ia<0;ia++)for(int ib=0;ib<5;ib++){
     OK(cudaMemset(flags,0,232*4));
     init<<<(K+255)/256,256>>>(Q,P,q,p,ib,center);
     for(int t=0;t<232-phase;t++){
      if(t==2&&ia>=0)addA<<<(D+255)/256,256>>>(q,ia);
      step<<<(K+255)/256,256>>>(q,p,src,flags+t,center,t);swap(q,p);
      observe<<<4,128>>>(q,out+502*(t+8+phase));
     }
     OK(cudaMemcpy(data.data(),out,data.size()*8,cudaMemcpyDeviceToHost));
     int flag;OK(cudaMemcpy(&flag,bad,4,cudaMemcpyDeviceToHost));
     int fg[232];OK(cudaMemcpy(fg,flags,232*4,cudaMemcpyDeviceToHost));
     if(flag)exit(3);
     for(int k=0;k<232;k++)if(fg[k]){flag=k+1;break;}
     fprintf(stderr,"run %d %d %d %d %d %d\n",ppm,phase,center,ia,ib,flag);
     fwrite(data.data(),8,data.size(),stdout);fflush(stdout);
    }
   }
   rest<<<(L+255)/256,256>>>(Q,P,src,1.,bad);swap(P,Q);
   history<<<4,128>>>(Q,out+502*(8+phase));
  }
 }
}
