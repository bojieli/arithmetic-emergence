#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__device__ int refl(int t,int H){return t<0?-t:t>H?2*H-t:t;}
__global__ void step(int H,int m,double h,double*q,double*p,double*src,double level,double* out){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=H*m*m)return;
 int x=i%H,y=i/H%m,z=i/(H*m);
 double u=q[i],acc=u*(.1*log(fmax(u*u,1e-100))-1);
 double S=0;
 for(int j=1;j<=5;j+=4){
  double d=0;
  for(int r=-j;r<=j;r+=2*j){
    int t=x+r;
    double xx=(t<0||t>=H)?-q[(t<0?-1-t:2*H-1-t)+H*((H-y)+m*(H-z))]:q[i+r];
    d+=xx-u;
    d+=q[i+H*(refl(y+r,H)-y)]-u;
    d+=q[i+H*m*(refl(z+r,H)-z)]-u;
  }
  S+=d*(j==1?.25:1.);
 }
 double value=2*u-p[i]+h*h*(S+acc+level*src[i]);
 p[i]=value;
 int dx=x-H/2;
 if(y==0&&z==0&&abs(dx)<64)out[64+dx]=value;
 if(dx==0&&z==0&&y<64)out[128+y]=value;
}
int main(int argc,char**argv){
 int H=atoi(argv[1])/2, m=H+1,L=H*m*m,T=atoi(argv[2]);
 if(H%2||H<128||T<1||T>24576)return 3;
 vector<double> a(L),s(L),o(192*32768);double norm=0;
 for(int i=0;i<L;i++){
  int x=i%H-H/2,y=i/H%m,z=i/(H*m);double r2=.04*(x*x+y*y+z*z);
  if(r2<=64){s[i]=exp(-r2/(2*1.6*1.6));norm+=.008*s[i]*(y?2:1)*(z?2:1);}
 }
 for(double&v:s)v/=norm;
 double *p,*q,*d,*out;
 for(double** t:{&p,&q,&d})OK(cudaMalloc(t,L*8ULL));OK(cudaMalloc(&out,o.size()*8));
 OK(cudaMemcpy(d,s.data(),L*8ULL,cudaMemcpyHostToDevice));
 for(int ppm:{-1000,0,1000}){
 double h=.19671567867310397,A=84.7944954564049;
 for(int i=0;i<L;i++)a[i]=(((i%H-H/2+i/H%m+i/(H*m))&1)?-A:A)*(1.+1.e-6*ppm);
 int ramp=8*(int)round(2*(2*H*.2)/h/8);
 if(ramp+T>32768)return 4;
 for(double*t:{p,q})OK(cudaMemcpy(t,a.data(),L*8ULL,cudaMemcpyHostToDevice));
 for(int n=0;n<T+ramp;n++){
   double level=(n>=ramp?1:.5-.5*cos(M_PI*n/ramp));
   step<<<(L+255)/256,256>>>(H,m,h,q,p,d,level,out+192*n);
   swap(p,q);
 }
 OK(cudaMemcpy(o.data(),out,o.size()*8,cudaMemcpyDeviceToHost));
 for(int n=ramp;n<ramp+T;n++)for(int dir:{1,-1,2})for(int j:{40,50,60})for(int k:{-1,1}){
    int i=dir==2?128+j+k:64+dir*(j+k);
    fwrite(o.data()+192*n+i,sizeof(double),1,stdout);
 }
 fprintf(stderr,"N %d ppm %d ramp %d ticks %d norm %.16g\n",H*2,ppm,ramp,T,norm);
 fflush(stdout);
 }
}
