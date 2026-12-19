#include <cuda_runtime.h>
#include <thrust/device_ptr.h>
#include <thrust/reduce.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__device__ int refl(int t,int H){return t<0?-t:t>H?2*H-t:t;}
__global__ void step(int N,int m,double h,double*q,double*p,double*src,double level,double* out){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=N*m*m)return;
 int x=i%N,y=i/N%m,z=i/(N*m);
 double u=q[i],acc=u*(.1*log(fmax(u*u,1e-100))-1);
 double S=0;
 for(int j=1;j<=5;j+=4){
  double d=0;
  for(int r=-j;r<=j;r+=2*j){
    int t=x+r;
    d+=q[i-x+(t<0?t+N:t>=N?t-N:t)]-u;
    d+=q[i+N*(refl(y+r,N/2)-y)]-u;
    d+=q[i+N*m*(refl(z+r,N/2)-z)]-u;
  }
  S+=d*(j==1?.25:1.);
 }
 double value=2*u-p[i]+h*h*(S+acc+level*src[i]);
 p[i]=value;
 if(y==0&&z==0&&x<64)out[x]=value;
}
__global__ void avg(const double*q,int N,int m,double*raw){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=N*m*m)return;
 int y=i/N%m,z=i/(N*m);
 raw[i]=(y&&y<m-1?2:1)*(z&&z<m-1?2:1)*q[i];
}
int main(int argc,char**argv){
 int N=atoi(argv[1]),H=N/2, m=H+1,L=N*m*m,T=24576;
 if(H%2||H<128)return 3;
 vector<double> a(L),s(L),v(L),o(64*32768);
 double *p,*q,*d,*out,*raw;
 for(double** t:{&p,&q,&d,&raw})OK(cudaMalloc(t,L*8ULL));OK(cudaMalloc(&out,o.size()*8));
 for(int width:{160,168}){
  double norm=0,bnorm=0,w=width*.01;
  fill(s.begin(),s.end(),0.);
  for(int i=0;i<L;i++){
   int x=min(i%N,N-i%N),y=i/N%m,z=i/(N*m);double r2=.04*(x*x+y*y+z*z);
   if(r2<=64){s[i]=exp(-r2/(2*1.6*1.6));norm+=.008*s[i]*(y?2:1)*(z?2:1);
              v[i]=exp(-r2/(2*w*w));bnorm+=.008*v[i]*(y?2:1)*(z?2:1);}
  }
  for(int i=0;i<L;i++){
   int x=(H-1-i%N+N)%N,y=H-i/N%m,z=H-i/(N*m);
   s[i]=s[i]/norm-v[x+N*(y+m*z)]/bnorm;
  }
  OK(cudaMemcpy(d,s.data(),L*8ULL,cudaMemcpyHostToDevice));
  for(int ppm:{-1000,0,1000}){
   double h=.19671567867310397,A=84.7944954564049;
   for(int i=0;i<L;i++)a[i]=(((i%N+i/N%m+i/(N*m))&1)?-A:A)*(1.+1.e-6*ppm);
   int ramp=8*(int)round(2*(N*.2)/h/8);
   if(ramp+T>32768)return 4;
   for(double*t:{p,q})OK(cudaMemcpy(t,a.data(),L*8ULL,cudaMemcpyHostToDevice));
   for(int n=0;n<T+ramp;n++){
     double level=(n>=ramp?1:.5-.5*cos(M_PI*n/ramp));
     step<<<(L+255)/256,256>>>(N,m,h,q,p,d,level,out+64*n);
     swap(p,q);
     if((n+1)%32==0){
      avg<<<(L+255)/256,256>>>(q,N,m,raw);
      auto x=thrust::device_pointer_cast(raw);
      fprintf(stderr,"mean %d %d %d %d %.16g\n",width,ppm,ramp,n+1,thrust::reduce(x,x+L,0.)/pow(N,3));
     }
   }
   OK(cudaMemcpy(o.data(),out,o.size()*8,cudaMemcpyDeviceToHost));
   for(int n=ramp;n<ramp+T;n++)for(int j:{40,50,60})for(int k:{-1,1})fwrite(o.data()+64*n+j+k,sizeof(double),1,stdout);
   fprintf(stderr,"N %d ppm %d ramp %d ticks %d norm %.16g %.16g\n",N,ppm,ramp,T,norm,bnorm);
   fflush(stdout);
  }
 }
}
