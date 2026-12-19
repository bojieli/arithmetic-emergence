#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr double pi=3.14159265358979323846,h=.19671567867310397,A=84.7944954564049;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ double C[50],S[50];
__global__ void seed(double*u,double*p,int n,int K){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/2500%n,y=i/5%50,x=i/250%10;
 p[i]=u[i]=((x+y+w)%2?-A:A);
}
__global__ void writeInput(double*u,int n,int K,int t,int mode){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/2500%n,y=i/5%50,x=i/250%10,z=i%5,k=i/(2500*n),a=mode==5?k:k/5,b=k%5;
 if(t==0)u[i]+=.01*C[10*((z+250-b*y)%5)];
 else u[i]+=.01*C[2*((5*a*x+y)%25)]*((mode!=1&&(x+y+w)%2)?-1:1);
}
__global__ void step(const double*u,double*p,int n,int K,const double* drive,int m){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/2500%n,y=i/5%50,x=i/250%10,z=i%5,base=i-i%2500;
 double s=u[i],d=0;
 for(int r=-1;r<=1;r+=2){
  d+=.25*(u[base+((x+10+r)%10*50+y)*5+z]-s);
  d+=.25*(u[base+(x*50+(y+r+50)%50)*5+(z+r*x+10)%5]-s);
  d+=.25*(u[i+2500*((w+r+n)%n-w)]-s);
  d+=u[base+((x+5)%10*50+y)*5+z]-s;
  d+=u[base+(x*50+(y+r*5+50)%50)*5+z]-s;
  d+=u[i+2500*((w+r*5+n)%n-w)]-s;
 }
 p[i]=2*s-p[i]+h*h*(d+s*(.1*log(fmax(s*s,1e-100))-1)+(m==2?0:drive[w]));
}
__global__ void observe(double*u,double4*out){
 int t=threadIdx.x,b=blockIdx.x;
 double r=0,j=0,v=0;
 for(int l=t;l<2500;l+=256){
  double s=u[2500*b+l];int y=l/5%50;
  v+=s;
  if(y%5==0){double g=s*C[10*(l%5)];r+=g*C[(2*y)%50];j-=g*S[(2*y)%50];}
 }
 __shared__ double4 z[256];z[t]=make_double4(r,j,v,0);__syncthreads();
 for(int l=128;l;l/=2){if(t<l){z[t].x+=z[t+l].x;z[t].y+=z[t+l].y;z[t].z+=z[t+l].z;}__syncthreads();}
 if(!t)out[b]=z[0];
}
int main(int argc,char**argv){
 int n=atoi(argv[1]);
 double c[50],s[50];for(int i=0;i<50;i++){c[i]=cos(2*pi*i/50);s[i]=sin(2*pi*i/50);}
 OK(cudaMemcpyToSymbol(C,c,sizeof(c)));OK(cudaMemcpyToSymbol(S,s,sizeof(s)));
 double *u,*p,*drive;double4 *out;
 for(double** a:{&u,&p})OK(cudaMalloc(a,8ULL*n*2500*25));
 OK(cudaMalloc(&drive,n*8));OK(cudaMalloc(&out,n*25*32));
 vector<double>d(n);vector<double4>r(n*25);
 for(int i=0;i<n;i++)d[i]=.0001*cos(2*pi*i/n);
 OK(cudaMemcpy(drive,d.data(),n*8,cudaMemcpyHostToDevice));
 for(int m:{0,1,2,3,4,5}){
  int k=m<3?25:m==3?1:5,K=k*n*2500;
  seed<<<(K+255)/256,256>>>(u,p,n,K);
  for(int t=0;t<320;t++){
   if((t==0&&(m<3||m==4))||(t==2&&(m<3||m==5)))writeInput<<<(K+255)/256,256>>>(u,n,K,t,m);
   step<<<(K+255)/256,256>>>(u,p,n,K,drive,m);swap(p,u);
   observe<<<n*k,256>>>(u,out);
   OK(cudaMemcpy(r.data(),out,n*k*32,cudaMemcpyDeviceToHost));
   for(int l=0;l<k;l++){
    double re=0,im=0,v=0;
    for(int w=0;w<n;w++){
     auto a=r[l*n+w];re+=a.x*a.x-a.y*a.y;im+=2*a.x*a.y;v+=a.z*d[w];
    }
    printf("%d %d %d %.17g %.17g %.17g\n",m,l,t+1,re/(250000*n),im/(250000*n),2*v/(.25*n));
   }
  }
  fflush(stdout);
 }
}
