#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#define CHECK(x) do {cudaError_t z=(x);if(z!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(z));exit(1);}}while(0)
double force(double x){return x==0?0:x*(.1*log(x*x)-1.3);}
double osc(double t){
    int n=ceil(abs(t)*256)+1;
    double h=t/n,a=1,b=0;
    for(int i=0;i<n;i++){
        double k=force(a),l=force(a+h*b/2),m=force(a+h*(b+h*k/2)/2),p=force(a+h*(b+h*l/2));
        a+=h*(b+h*(k+l+m)/6);
        b+=h*(k+2*l+2*m+p)/6;
    }return a;
}
#include <algorithm>
#include <map>
#include <tuple>
constexpr double TAU=6.283185307179586476925286766559;
__host__ __device__ double cell(int i,int mode){
 if(mode==3||i%5==0)return 1.;
 return (i%5==1||i%5==4)?.483223994571686:.1348099941782089;
}
struct Graph{
 int m,h,n,g;double dt,H;
 __device__ int id(int x,int y,int w){return ((w*h+y)*m+x)*5;}
 __device__ double rhs(int i,const double* u,double& e){
   int r=i%5,k=i/5,x=k%m,y=k/m%h,w=k/(m*h);
   int a=5*m,b=a*h,N=n*b;
   bool flat=(g>=2);
   int j=flat?int(y==h/2-1):x%5;
   int l=flat?int(y==h/2):x%5;
   int J=flat?int(y>=h/2-5&&y<h/2):0;
   int L=flat?int(y>=h/2&&y<h/2+5):0;
   int offsets[12]={x==m-1?5-a:5,x?-5:a-5,(y==h-1?a-b:a)+(r+j)%5-r,(y?-a:b-a)+(r+5-l)%5-r,w==n-1?b-N:b,w?-b:N-b,
      x>=m-5?25-a:25,x<5?a-25:-25,(y>=h-5?5*a-b:5*a)+(r+J)%5-r,(y<5?b-5*a:-5*a)+(r+5-L)%5-r,
      w>=n-5?5*b-N:5*b,w<5?N-5*b:-5*b};
   double q=u[i],s=0;e=0;
   for(int o=0;o<12;o++){
      double weight=o<6?.25:(g==1?0.:1./(H*H));
      double d=u[i+offsets[o]]-q;
      s+=weight*d;e+=weight*d*d;
   }
   double z=.1*log(fmax(q*q,1e-100));
   e=e*.5+q*q*(1.1-z);
   return s+(-1+z)*q;
 }
};
__global__ void update(Graph graph,const double* u,double* p,int N){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=N)return;
 double e;p[i]=2*u[i]-p[i]+graph.dt*graph.dt*graph.rhs(i,u,e);
}
struct Moment{double e,z,xc,xs,wc,ws;};
struct Obs{double x,w,energy,tag,coreE,coreZ,angleC,absC,angleD,absD;};
__device__ double sum256(double v){
 __shared__ double part[8];int i=threadIdx.x;
 for(int k=16;k;k/=2)v+=__shfl_down_sync(0xffffffff,v,k);
 if(i%32==0)part[i/32]=v;
 __syncthreads();
 v=(i<8)?part[i]:0;
 if(i<32)for(int k=16;k;k/=2)v+=__shfl_down_sync(0xffffffff,v,k);
 __syncthreads();
 return v;
}
__global__ void init(Graph g,const double*amp,double* u,int axis,double v,double eps,double t){
 int k=blockIdx.x*256+threadIdx.x;if(k>=g.m*g.h*g.n)return;
 int x=k%g.m,y=k/g.m%g.h,w=k/(g.m*g.h),X=x>g.m/2?x-g.m:x,Y=y>g.h/2?y-g.h:y,W=w>g.n/2?w-g.n:w;
 double h=g.H*.2,c2=1+.25*h*h,gamma=1/sqrt(1-v*v/c2),dx=axis==0?0:axis==1?1:sqrt(.5),dw=axis==1?0:axis==0?1:sqrt(.5);
 double Q=h*(dx*X+dw*W),S=gamma*(t-v*Q/c2),delta=gamma*(Q-v*t)-Q,U=h*X+dx*delta,V=h*W+dw*delta;
 double env=exp(-.05*(U*U+h*h*Y*Y+V*V)/c2);
 int key=axis==0?W:axis==1?X:X+W;
 double a=env*amp[key+g.m+g.n],d=eps*env*cell(x,0),F=sqrt(1.3+.25*1.0335520108566278);
 for(int r=0;r<5;r++)u[5*k+r]=a+d*cos(TAU*r/5+F*S);
}
__device__ int site(Graph g,int x,int y,int w){return g.id((x%g.m+g.m)%g.m,(y%g.h+g.h)%g.h,(w%g.n+g.n)%g.n);}
__global__ void inject(Graph g,double*u,int x,int w,int a,int b,int k){
 if(threadIdx.x!=0)return;
 if(a!=9)u[site(g,x+a,0,w)]+=1.;
 if(b!=9)for(int j=-2;j<=2;j++)u[site(g,x+j,b,w+3-abs(b))+k]+=1.;
}
constexpr int channels=24;
__global__ void measure(Graph g,const double* u,const double* U,const double* A,const double* B,
                        double mx,double mw,double fx,double fw,double ox,double ow,double*buf){
 int t=blockIdx.x*256+threadIdx.x;
 double total=0,d2=0,bias=0;
 bool active[8]={false,false,false,false,false,false,false,false};
 if(t<g.m*g.n*g.h){
    int x=t%g.m,y=t/g.m%g.h,w=t/(g.m*g.h);
    if(y>g.h/2)y-=g.h;
    active[0]=true;
    for(int j=0;j<4;j++){
      double cx=j==0?mx:j==1?ox:j==2?2*ox-mx:fx;
      double cw=j==0?mw:j==1?ow:j==2?2*ow-mw:fw;
      double a=remainder(x-cx,double(g.m)),b=remainder(w-cw,double(g.n)),r=a*a+y*y+b*b;
      active[1+j]=r<=625.000000001;
      if(j<3)active[5+j]=r<=156.250000001;
    }
    double z[5];
    for(int k=0;k<5;k++){
      int i=t*5+k;
      z[k]=(u[i]-A[i])-(B[i]-U[i]);total+=z[k];d2+=z[k]*z[k];
    }
    for(double q:z){double a=q-total/5;bias+=a*a;}
 }
 for(int j=0;j<8;j++){
    double a=sum256(active[j]?total:0);
    double b=sum256(active[j]?d2:0);
    double c=sum256(active[j]?bias:0);
    if(threadIdx.x==0){
      int k=channels*blockIdx.x+3*j;
      buf[k]=a;buf[k+1]=b;buf[k+2]=c;
    }
 }
}
int main(int argc,char**argv){
 int count;CHECK(cudaGetDeviceCount(&count));if(count!=1||argc!=17)return 2;
 int axis=atoi(argv[1]),o=atoi(argv[2]),w=atoi(argv[3]),save=atoi(argv[4]);
 double xs[6],ws[6];for(int j=0;j<6;j++){xs[j]=atof(argv[5+2*j]);ws[j]=atof(argv[6+2*j]);}
 const int m=300,h=120,n=300,L=m*h*n,N=5*L;
 const double v=.35,H=1,dt=.2,micro=.2,c2=1.01,gamma=1/sqrt(1-v*v/c2);
 Graph g{m,h,n,0,dt,H};
 double *u,*p,*U,*P,*buf,*oscbuf;
 CHECK(cudaMalloc(&U,8ULL*N));CHECK(cudaMalloc(&P,8ULL*N));CHECK(cudaMalloc(&u,8ULL*N));CHECK(cudaMalloc(&p,8ULL*N));
 std::vector<double>amp(2*(m+n)+1);CHECK(cudaMalloc(&oscbuf,8*amp.size()));
 for(int j=0;j<2;j++){
   double t=-dt*j;int bound=axis==2?m:m/2;
   for(int k=-bound;k<=bound;k++)amp[k+m+n]=osc(gamma*(t-v*(axis==2?sqrt(.5):1.)*micro*k/c2));
   CHECK(cudaMemcpy(oscbuf,amp.data(),8*amp.size(),cudaMemcpyHostToDevice));
   init<<<(L+255)/256,256>>>(g,oscbuf,j?P:U,axis,v,.004,t);
 }
 for(int step=0;step<300;step++){
   update<<<(N+255)/256,256>>>(g,U,P,N);std::swap(U,P);
 }
 CHECK(cudaGetLastError());
 int times[6]={3,5,25,50,100,120};
 size_t freeB,totalB;CHECK(cudaMemGetInfo(&freeB,&totalB));
 if(freeB<22ULL*1024*1024*1024)return 3;
 double* history[7][6];
 for(int i=0;i<7;i++)for(int j=0;j<6;j++)CHECK(cudaMalloc(&history[i][j],8ULL*N));
 constexpr int nb=(L+255)/256;
 std::vector<double>q(6*nb*channels);
 CHECK(cudaMalloc(&buf,8*q.size()));
 if(save){CHECK(cudaMemset(U,0,8ULL*N));CHECK(cudaMemset(P,0,8ULL*N));}
 auto trial=[&](int a,int b,int k,int index){
      CHECK(cudaMemcpy(u,U,8ULL*N,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(p,P,8ULL*N,cudaMemcpyDeviceToDevice));
      int j=0;
      for(int tick=0;tick<=120;tick++){
         if(tick==0&&a!=9)inject<<<1,1>>>(g,u,o,w,a,9,k);
         if(tick==1&&b!=9)inject<<<1,1>>>(g,u,o,w,9,b,k);
         if(tick==times[j]){
            if(index>=0){CHECK(cudaMemcpy(history[index][j],u,8ULL*N,cudaMemcpyDeviceToDevice));}
            else measure<<<nb,256>>>(g,u,history[0][j],history[a+3][j],history[6][j],xs[j],ws[j],xs[0],ws[0],o,w,buf+j*nb*channels);
            j++;
         }
         if(tick!=120){update<<<(N+255)/256,256>>>(g,u,p,N);std::swap(u,p);}
      }
      CHECK(cudaGetLastError());
      if(index>=0)return;
      CHECK(cudaMemcpy(q.data(),buf,8*q.size(),cudaMemcpyDeviceToHost));
      printf("%d %d %d %d %d",axis,save,a,b,k);
      for(int i=0;i<6;i++){
         long double sum[channels]={};
         for(int block=0;block<nb;block++)for(int l=0;l<channels;l++)sum[l]+=q[(i*nb+block)*channels+l];
         for(long double z:sum)printf(" %.21Lg",z);
      }
      puts("");fflush(stdout);
 };
 trial(9,9,0,0);
 for(int a=-2;a<=2;a++)trial(a,9,0,a+3);
 for(int b=-2;b<=2;b++){
   for(int k=0;k<5;k++){
      trial(9,b,k,6);
      for(int a=-2;a<=2;a++)trial(a,b,k,-1);
   }
   fprintf(stderr,"done axis %d blank %d b %d\n",axis,save,b);
 }
}
