#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
#define CHECK(x) do{auto e=(x);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ int idx[125*5];
__constant__ double wt[5];
__global__ void step(const double *a,double *b,double *next,int n,double h,double dt,bool first){
 int r=blockIdx.x*blockDim.x+threadIdx.x,c=blockIdx.y;
 if(r>=n||!r)return;
 int i=c*n+r;double v=a[i],R=r*h,inv=1/R;
 double m=r==1?-a[i]:a[i-2],p=r+2<n?a[i+2]:a[c*n+2*n-r-3];
 double lap=(16*(a[i-1]+(r+1<n?a[i+1]:v))-m-p-30*v)/(12*h*h);
 double g=0;
 for(int k=0;k<5;k++){double x=a[idx[c*5+k]*n+r];g+=wt[k]*x*(2+x*inv);}
 double acc=lap-.5*(1+v*inv)*g;
 double d=fmax(0.,(R-400)/400),f=.25*dt*d*d*d;
 next[i]=first?v+dt*(b[i]+.5*dt*acc):(2*v-(1-f)*b[i]+dt*dt*acc)/(1+f);
}

__global__ void correct(const double *a,const double *b,double *next,int n,double h,double dt,bool first){
 int r=blockIdx.x+401,c=threadIdx.x;
 int N=n-1,i=c*n+r;
 double old=0,m=0,u=0,um=0,umm=0,ummm=0;
 if(c<125){
  old=b[i];m=next[i];
  if(r>=N-1){int j=c*n+N;u=a[j];um=a[j-1];umm=a[j-2];ummm=a[j-3];}
 }
 __shared__ double sums[6][4];
 double v[6]={old,m,u,um,umm,ummm};
 int lane=c%32;
 for(int q=0;q<(r>=N-1?6:2);q++){
  for(int d=16;d;d/=2)v[q]+=__shfl_down_sync(0xffffffff,v[q],d);
  if(!lane)sums[q][c/32]=v[q];
 }
 __syncthreads();
 for(int q=0;q<(r>=N-1?6:2);q++){
  v[q]=sums[q][0]+sums[q][1]+sums[q][2]+sums[q][3];
 }
 old=v[0];m=v[1];u=v[2];um=v[3];umm=v[4];ummm=v[5];
 double d=(r*h-400)/400,f=.25*dt*d*d*d;
 double corr=first?0.:f*(m-old);
 double ih=1/(12*h*h);
 if(r==N-1){
  double near=ih*(-ummm+16*umm-30*um+16*u-u);
  corr+=(first?.5:1.)*dt*dt*((umm-2*um+u)/(h*h)-near);
 }
 if(r==N){
  double heart=ih*(-umm+16*um-30*u+16*u-um);
  double dl=2*(um-u)/(h*h)-heart;
  corr=first?.5*dt*dt*(dl-2*old/h):(m+corr+dt*dt*dl+dt/h*old)/(1+dt/h)-m;
 }
 if(c<125)next[i]+=corr/125;
}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]);int n=lround(800/h)+1,T=atoi(argv[3]),N=125*n;
 if(h!=1)return 6;
 int ids[625];double w[5];vector<double> x(N),y(N);
 if(fread(ids,4,625,stdin)!=625||fread(w,8,5,stdin)!=5||fread(x.data(),8,N,stdin)!=N||fread(y.data(),8,N,stdin)!=N)return 2;
 CHECK(cudaMemcpyToSymbol(idx,ids,sizeof(ids)));CHECK(cudaMemcpyToSymbol(wt,w,sizeof(w)));
 double *a,*b,*next;CHECK(cudaMalloc(&next,8*N));CHECK(cudaMemset(next,0,8*N));CHECK(cudaMalloc(&a,8*N));CHECK(cudaMalloc(&b,8*N));
 CHECK(cudaMemcpy(a,x.data(),8*N,cudaMemcpyHostToDevice));CHECK(cudaMemcpy(b,y.data(),8*N,cudaMemcpyHostToDevice));
 for(long long t=0;t<=lround(T/dt);t++){
 if(t%lround((t*dt<=2000?1.:500.)/dt)==0){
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
   for(int k=0;k<5;k++){double q=x[ids[5*c+k]*n+r];g+=w[k]*q*(2+q/R);}
   double lap=(16*(x[j-1]+x[j+1])-(r==1?-u:x[j-2])-x[j+2]-30*u)/(12*h*h);
   double p=t?(u-y[j])/dt+.5*dt*(lap-.5*(1+u/R)*g):y[j];
   double dr=(8*(x[j+1]-x[j-1])+(r==1?-u:x[j-2])-x[j+2])/(12*h)-u/R;
   K+=p*p*.5*h/125;G+=dr*dr*.5*h/125;V+=a*g*.125*h/125;
   if(r%50==0&&c==124)E[r/50-1]=K+G+V;
 }
 double mu=0;for(int c=0;c<125;c++)mu+=x[c*n+1]/(125*h);
 printf("%.2f %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",t*dt,sqrt(tr*h/125),sqrt(tot*h/125),sqrt(core/125)/h,sqrt(vel*h/125),E[0],E[1],E[2],K,G,V,mu);fflush(stdout);
 if(!isfinite(tot))return 3;
 }
 step<<<dim3((n+127)/128,125),128>>>(a,b,next,n,h,dt,!t);correct<<<n-401,128>>>(a,b,next,n,h,dt,!t);swap(a,b);swap(a,next);
 }
}
