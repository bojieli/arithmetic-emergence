#include <cstdio>
#include <cstring>
#include <vector>
#include <cstdlib>
#include <cmath>
#include <cuda_runtime.h>
using namespace std;
#define gpu(x) do{cudaError_t e=x;if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(9);}}while(0)
__constant__ int idx[625];
__constant__ double wt[5];
__global__ void step(double *a,double *b,int n,const double4 *g,double dt,bool first,bool lin,double *save){
 int r=blockIdx.x*blockDim.x+threadIdx.x,k=blockIdx.y;
 if(r>=n)return;
 int i=k*n+r;
 double x=a[i];
 double4 l=g[r];
 double lap=l.x*(a[i-(r>0)]-x)+l.y*(a[i+(r+1<n)]-x);
 double z=0;
 #pragma unroll
 for(int p=0;p<5;p++){
  double v=a[idx[5*k+p]*n+r];z+=wt[p]*v*(lin?1:(2+v));
 }
 double f=lap-(lin?z:.5*(1+x)*z);
 double next=first?x+dt*(b[i]*(1-l.z)+.5*dt*f):(2*x-(1-l.z)*b[i]+dt*dt*f)/(1+l.z);
 if(save){
  save[i]=x;save[i+125*n]=first?b[i]:(next-b[i])/(2*dt);
 }
 b[i]=next;
}
int main(){
 FILE*f=fopen("inputs.bin","rb");
 int ids[625];double w[5],ref,m,F[6][125];
 if(!f||fread(ids,4,625,f)!=625||fread(w,8,5,f)!=5||fread(&ref,8,1,f)!=1||fread(&m,8,1,f)!=1||fread(F,8,750,f)!=750)return 2;
 fclose(f);
 gpu(cudaMemcpyToSymbol(idx,ids,sizeof(ids)));gpu(cudaMemcpyToSymbol(wt,w,sizeof(w)));
 char mode[64];int d,bit,L;double h,dt,W,A;
 while(scanf("%63s%d%d%lf%lf%d%lf%lf",mode,&d,&bit,&h,&dt,&L,&W,&A)==8){
  bool lin=!strcmp(mode,"linear");
  int p=!strcmp(mode,"random")?2:0,n=L/h,N=125*n;
  vector<double> init(2*N),obs(2*N);
  vector<double4> g(n);
  for(int r=0;r<n;r++){
   double R=(r+.5)*h,u=pow(double(r),d-1),v=pow(double(r+1),d-1),vol=(pow(double(r+1),d)-pow(double(r),d))/d;
   g[r]=make_double4(r?u/(vol*h*h):0,v/(vol*h*h),(d==1?0.:.25)*dt*pow(fmax(0.,2*R/L-1),3),vol);
   double amp=A*exp(-.5*R*R/(W*W));
   for(int k=0;k<125;k++){
    init[k*n+r]=amp*(F[p][k]+F[4][k]);
    init[N+k*n+r]=amp*m*(bit*F[p+1][k]+F[5][k]);
   }
  }
  double *a,*b,*s; double4 *G;
  gpu(cudaMalloc(&G,n*sizeof(double4)));gpu(cudaMalloc(&a,8*N));gpu(cudaMalloc(&b,8*N));gpu(cudaMalloc(&s,16*N));
  gpu(cudaMemcpy(a,init.data(),8*N,cudaMemcpyHostToDevice));gpu(cudaMemcpy(b,init.data()+N,8*N,cudaMemcpyHostToDevice));gpu(cudaMemcpy(G,g.data(),n*sizeof(double4),cudaMemcpyHostToDevice));
  int stride=lround(100/dt);
  for(int t=0;t<=400*stride;t++){
   bool read=t%stride==0;
   step<<<dim3((n+127)/128,125),128>>>(a,b,n,G,dt,t==0,lin,read?s:nullptr);
   swap(a,b);
   if(!read) continue;
   gpu(cudaMemcpy(obs.data(),s,16*N,cudaMemcpyDeviceToHost));
   double J=0,Q=0,neutral=0;
   for(int l=0;l<25;l++){
    double qr=0,qi=0,pr=0,pi=0;
    for(int z=0;z<5;z++){
     int i=(l*5+z)*n+10/h;
     double u=(obs[i]+obs[i-1])*.1,v=(obs[i+N]+obs[i-1+N])*.1/m;
     double C=cos(z*4*M_PI/5),S=-sin(z*4*M_PI/5);
     qr+=u*C;qi+=u*S;pr+=v*C;pi+=v*S;neutral+=u/25;
    }
    J+=4*(qi*pr-qr*pi)/25;Q+=2*(qr*qr+qi*qi+pr*pr+pi*pi)/25;
   }
   double E=0,inner=0;
   if(!(t%(10*stride))){
    for(int r=0;r<n;r++)for(int k=0;k<125;k++){
     int i=k*n+r;double x=obs[i],v=obs[N+i],z=0;
     for(int j=0;j<5;j++){
      double l=obs[ids[5*k+j]*n+r]; z+=w[j]*l*(lin?1:2+l);
     }
     double e=(.5*v*v+(lin?.5*x*z:.125*x*(2+x)*z)+.5*g[r].y*pow(obs[i+(r+1<n)]-x,2))*g[r].w;
     E+=e;
     if((r+.5)*h<100)inner+=e;
    }
    E*=pow(double(h),d)/125;inner*=pow(double(h),d)/125;
   }
   printf("%s %d %d %d %.12g %.12g %.12g %.12g %.12g\n",mode,d,bit,t/stride*100,J,Q,neutral,E,inner);
   if(!isfinite(J+Q+neutral+E+inner)){fprintf(stderr,"failure %s %d %d %d\n",mode,d,bit,t);break;}
  }
  fflush(stdout);gpu(cudaFree(a));gpu(cudaFree(b));gpu(cudaFree(G));gpu(cudaFree(s));
  fprintf(stderr,"completed %s %d %d\n",mode,d,bit);
 }
}
