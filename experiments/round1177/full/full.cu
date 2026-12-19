#include <cuda_runtime.h>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
#define CK(cmd) do{auto e=(cmd);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ int ids[500];
__constant__ double trig[4][5];
__global__ void init(double* a,double* b,int n,double center,double mass){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=n)return;
 int q=blockIdx.y,k=q*n+i;
 double x=64.*i/n-center,f=0;
 for(int j=-3;j<=3;j++){
    double z=(x+j*64)/8;f+=exp(-.5*z*z);
 }
 a[k]=f*trig[0][q/25];b[k]=mass*f*trig[1][q/25];
}
__global__ void step(const double* __restrict__ a,double* __restrict__ b,const double* __restrict__ stiffness,int n,int first,double A,double dt,double ratio,double uniform){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=n)return;
 int q=blockIdx.y,k=q*n+i;
 double u=a[k],F=4*u*(2+A*u);
 #pragma unroll
 for(int l=0;l<4;l++){
    double v=a[ids[4*q+l]*n+i];
    F-=v*(2+A*v);
 }
 int j=i%1000;
 double r=uniform?uniform:stiffness[1000*q+j];
 double l=uniform?uniform:stiffness[1000*q+(j?j-1:999)];
 double flux=r*(a[k+(i==n-1?1-n:1)]-u)+l*(a[k+(i?-1:n-1)]-u);
 double d=ratio*flux-dt*dt*(1+A*u)*F/16;
 b[k]=first?u+dt*b[k]+.5*d:2*u-b[k]+d;
}
// Diagnostics use real-space adjacent-time differences and all 25 orbits.
__global__ void readout(const double* __restrict__ a,const double* __restrict__ b,int n,double dt,double* out){
 int i=blockDim.x*blockIdx.x+threadIdx.x;
 double charge=0,norm=0,leak=0;
 if(i<n){
    double means[5]={0,0,0,0,0};
    for(int j=0;j<25;j++){
       double f[4]={0,0,0,0},p[4]={0,0,0,0};
       #pragma unroll
       for(int x=0;x<5;x++){
          int k=i+n*(25*x+j);
          double u=a[k],y=(b[k]-u)/dt;
          means[x]+=u;norm+=u*u;
          #pragma unroll
          for(int l=0;l<4;l++){
             f[l]+=u*trig[l][x];p[l]+=y*trig[l][x];
          }
       }
       charge+=f[0]*p[1]-f[1]*p[0]+2*(f[2]*p[3]-f[3]*p[2]);
    }
    for(int x=0;x<5;x++){
       double mean=means[x]/25;
       for(int j=0;j<25;j++){
          double z=a[i+n*(25*x+j)]-mean;
          leak+=z*z;
       }
    }
 }
 __shared__ double sum[3][128];
 int t=threadIdx.x;
 sum[0][t]=charge;sum[1][t]=norm;sum[2][t]=leak;
 for(int d=64;d;d/=2){
    __syncthreads();
    if(t<d)for(int j=0;j<3;j++)sum[j][t]+=sum[j][t+d];
 }
 if(t==0)for(int j=0;j<3;j++)out[3*blockIdx.x+j]=sum[j][0];
}
int main(int argc,char **argv){
 int phase=atoi(argv[1]);
 int graph[500];double tab[4][5],H;
 vector<double> st(125000);
 FILE *fp=fopen("inputs.bin","rb");if(!fp||fread(graph,4,500,fp)!=500||fread(st.data(),8,125000,fp)!=125000||fread(&H,8,1,fp)!=1)return 2;
 fclose(fp);
 for(int i=0;i<5;i++)for(int j=0;j<2;j++){
    double t=2*M_PI*(1+j)*i/5;
    tab[j*2][i]=cos(t);tab[j*2+1][i]=sin(t);
 }
 CK(cudaMemcpyToSymbol(ids,graph,sizeof(graph)));CK(cudaMemcpyToSymbol(trig,tab,sizeof(tab)));
 double *a,*b,*d,*result;
 int N=16000;
 CK(cudaMalloc(&a,N*125*8));CK(cudaMalloc(&b,N*125*8));CK(cudaMalloc(&d,125000*8));CK(cudaMalloc(&result,251*((N+127)/128)*24));
 CK(cudaMemcpy(d,st.data(),125000*8,cudaMemcpyHostToDevice));
 double center=32+phase*64*sqrt(2.)/13;
 double mass=sqrt((1-cos(2*M_PI/5))/4);
 printf("phase,n,ratio,uniform,j,A,sample,J,norm2,leak2\n");
 for(int n:{1000,2000,4000,8000,16000})for(int uniform=0;uniform<=1;uniform++)for(int ratio:{2,4})for(int j=-6;j<=3;j++){
    if(uniform&&(phase||n!=2000||ratio==4))continue;
    if(ratio==4&&(n!=4000&&n!=16000))continue;
    if(ratio==4&&j!=-6&&j!=0&&j!=3)continue;
    double A=j==-6?0:ldexp(.009208151015845567,j);
    double dt=64./n/ratio;
    int steps=n*ratio/2,blocks=(n+127)/128,stride=steps/250;
    dim3 grid((n+255)/256,125);
    init<<<grid,256>>>(a,b,n,center,mass);
    for(int t=0;t<=steps;t++){
        step<<<grid,256>>>(a,b,d,n,t==0,A,dt,1./(ratio*ratio),uniform?H:0.);
        if(t%stride==0)readout<<<blocks,128>>>(a,b,n,dt,result+3*blocks*(t/stride));
        swap(a,b);
    }
    CK(cudaGetLastError());
    vector<double> buf(3*blocks*251);
    CK(cudaMemcpy(buf.data(),result,buf.size()*8,cudaMemcpyDeviceToHost));
    for(int k=0;k<251;k++){
       long double v[3]={};
       for(int l=0;l<blocks;l++)for(int y=0;y<3;y++)v[y]+=buf[3*(blocks*k+l)+y];
       printf("%d,%d,%d,%d,%d,%.17g,%d,%.17g,%.17g,%.17g\n",phase,n,ratio,uniform,j,A,k,double(v[0])*64/(625*n),double(v[1])*64/(125*n),double(v[2])*64/(125*n));
    }
    fflush(stdout);
    fprintf(stderr,"%d %d %d %d\n",n,ratio,uniform,j);
 }
 fprintf(stderr,"DONE\n");
}
