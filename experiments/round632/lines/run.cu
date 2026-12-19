#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <string>
#include <cstdlib>
#include <vector>
using namespace std;
#define CHECK(x) do{auto e=(x);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ int idx[125*31];
__constant__ double wt[31];
__global__ void step(const double *a,double *b,int n,double h,double dt,bool first){
 int r=blockIdx.x*blockDim.x+threadIdx.x,c=blockIdx.y;
 if(r>=n||!r)return;
 int i=c*n+r;double v=a[i],R=r*h,inv=1/R;
 double m=r==1?-a[i]:a[i-2],p=r+2<n?a[i+2]:a[c*n+2*n-r-3];
 double lap=(16*(a[i-1]+(r+1<n?a[i+1]:v))-m-p-30*v)/(12*h*h);
 double g=0;
 for(int k=0;k<31;k++){double x=a[idx[c*31+k]*n+r];g+=wt[k]*x*(2+x*inv);}
 double acc=lap-.5*(1+v*inv)*g;
 double d=fmax(0.,(R-400)/400),f=.25*dt*d*d*d;
 b[i]=first?v+dt*(b[i]+.5*dt*acc):(2*v-(1-f)*b[i]+dt*dt*acc)/(1+f);
}
__global__ void record(double *a,int n,double4 *out,int j){
 __shared__ double4 tmp[128];
 int c=threadIdx.x;
 double v=c<125?a[c*n+1]/125:0;
 double z=8*M_PI*(c%5)/5,x=-2*M_PI*(c/25)/5-z;
 tmp[c]=make_double4(v*cos(z),v*sin(z),v*cos(x),v*sin(x));__syncthreads();
 for(int l=64;l;l>>=1){if(c<l){auto b=tmp[c+l];tmp[c].x+=b.x;tmp[c].y+=b.y;tmp[c].z+=b.z;tmp[c].w+=b.w;}__syncthreads();}
 if(!c)out[j]=tmp[0];
}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]);int n=lround(800/h)+1,T=atoi(argv[3]),N=125*n;
 int ids[3875];double w[31];vector<double> x(N),y(N);
 if(fread(ids,4,3875,stdin)!=3875||fread(w,8,31,stdin)!=31||fread(x.data(),8,N,stdin)!=N||fread(y.data(),8,N,stdin)!=N)return 2;
 CHECK(cudaMemcpyToSymbol(idx,ids,sizeof(ids)));CHECK(cudaMemcpyToSymbol(wt,w,sizeof(w)));
 double *a,*b;CHECK(cudaMalloc(&a,8*N));CHECK(cudaMalloc(&b,8*N));
 CHECK(cudaMemcpy(a,x.data(),8*N,cudaMemcpyHostToDevice));CHECK(cudaMemcpy(b,y.data(),8*N,cudaMemcpyHostToDevice));
 double4 *out;CHECK(cudaMalloc(&out,500*sizeof(double4)));double4 buf[500];
 string path=string(argv[4])+".bin";FILE *fp=fopen(path.c_str(),"wb");if(!fp)return 4;
 for(int t=0;t<=lround(T/dt);t++){
 if(t%lround(2/dt)==0)record<<<1,128>>>(a,n,out,(t/lround(2/dt))%500);
 if((t+int(lround(2/dt)))%lround(1000/dt)==0){
 CHECK(cudaMemcpy(buf,out,sizeof(buf),cudaMemcpyDeviceToHost));if(fwrite(buf,sizeof(buf),1,fp)!=1)return 5;fflush(fp);}
 if(t%lround(1000/dt)==0){
 CHECK(cudaMemcpy(x.data(),a,8*N,cudaMemcpyDeviceToHost));CHECK(cudaMemcpy(y.data(),b,8*N,cudaMemcpyDeviceToHost));
 double tr=0,tot=0,core=0,vel=0,am=0;
 for(int r=1;r*h<=60;r++)for(int z=0;z<5;z++){
 double u=0,v=0;for(int j=0;j<25;j++){int i=(5*j+z)*n+r;u+=x[i]/25;v+=(t?(x[i]-y[i])/dt:y[i])/25;}
 for(int j=0;j<25;j++){int i=(5*j+z)*n+r;double q=x[i],p=t?(q-y[i])/dt:y[i];
 tr+=(q-u)*(q-u)+6.25*(p-v)*(p-v);tot+=q*q+6.25*p*p;vel+=p*p;
 if(r==1)core+=q*q+6.25*p*p;}}
 double E[3]={},K=0,G=0,V=0;
 for(int r=1;r*h<=150;r++)for(int c=0;c<125;c++){
   int j=c*n+r;double R=r*h,u=x[j],a=u*(2+u/R),g=0;
   for(int k=0;k<31;k++){double q=x[ids[31*c+k]*n+r];g+=w[k]*q*(2+q/R);}
   double lap=(16*(x[j-1]+x[j+1])-(r==1?-u:x[j-2])-x[j+2]-30*u)/(12*h*h);
   double p=t?(u-y[j])/dt+.5*dt*(lap-.5*(1+u/R)*g):y[j];
   double dr=(8*(x[j+1]-x[j-1])+(r==1?-u:x[j-2])-x[j+2])/(12*h)-u/R;
   K+=p*p*.5*h/125;G+=dr*dr*.5*h/125;V+=a*g*.125*h/125;
   if(r%50==0&&c==124)E[r/50-1]=K+G+V;
 }
 printf("%.2f %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",t*dt,sqrt(tr*h/125),sqrt(tot*h/125),sqrt(core/125)/h,sqrt(vel*h/125),E[0],E[1],E[2],K,G,V);fflush(stdout);
 if(!isfinite(tot))return 3;
 }
 step<<<dim3((n+127)/128,125),128>>>(a,b,n,h,dt,!t);swap(a,b);
 }
}
