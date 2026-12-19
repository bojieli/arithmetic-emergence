#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
#define CHECK(x) do{auto e=(x);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ int idx[125*5];
__constant__ double wt[5];
__global__ void step(const double *a,double *b,int n,double h,double dt,bool first){
 int r=blockIdx.x*blockDim.x+threadIdx.x,c=blockIdx.y;
 if(r>=n||!r)return;
 int i=c*n+r;double v=a[i],R=r*h,inv=1/R;
 double m=r==1?-a[i]:a[i-2],p=r+2<n?a[i+2]:a[c*n+2*n-r-3];
 double lap=(16*(a[i-1]+(r+1<n?a[i+1]:v))-m-p-30*v)/(12*h*h);
 double g=0;
 for(int k=0;k<5;k++){double x=a[idx[c*5+k]*n+r];g+=wt[k]*x*(2+x*inv);}
 double acc=lap-.5*(1+v*inv)*g;
 double d=fmax(0.,(R-400)/400),f=.25*dt*d*d*d;
 b[i]=first?v+dt*(b[i]+.5*dt*acc):(2*v-(1-f)*b[i]+dt*dt*acc)/(1+f);
}
__global__ void measure(double *a,double *b,double *out,int n,double dt){
 int c=threadIdx.x;if(c>=125)return;
 int r=100,i=c*n+r;double R=r,u=a[i],v=a[i+1],g=0;
 for(int j=0;j<5;j++){int k=idx[5*c+j]*n+r;double x=a[k];g+=wt[j]*x*(2+x/R);}
 double lap=(16*(v+a[i-1])-a[i-2]-a[i+2]-30*u)/12;
 double p=(u-b[i])/dt+.5*dt*(lap-.5*(1+u/R)*g);
 double d=(8*(v-a[i-1])+a[i-2]-a[i+2])/12-u/R;
 out[c]-=p*d;
}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]);int n=lround(800/h)+1,T=atoi(argv[3]),N=125*n;
 int ids[625];double w[5];vector<double> x(N),y(N);
 if(fread(ids,4,625,stdin)!=625||fread(w,8,5,stdin)!=5||fread(x.data(),8,N,stdin)!=N||fread(y.data(),8,N,stdin)!=N)return 2;
 CHECK(cudaMemcpyToSymbol(idx,ids,sizeof(ids)));CHECK(cudaMemcpyToSymbol(wt,w,sizeof(w)));
 double *a,*b;CHECK(cudaMalloc(&a,8*N));CHECK(cudaMalloc(&b,8*N));
 CHECK(cudaMemcpy(a,x.data(),8*N,cudaMemcpyHostToDevice));CHECK(cudaMemcpy(b,y.data(),8*N,cudaMemcpyHostToDevice));
 double *flux;CHECK(cudaMalloc(&flux,sizeof(double)*125));CHECK(cudaMemset(flux,0,sizeof(double)*125));
 double hist[125];
 for(int t=0;t<=lround(T/dt);t++){
 if(t%lround(1/dt)==0 && t>0)measure<<<1,128>>>(a,b,flux,n,dt);
 if(t%lround(500/dt)==0){
 CHECK(cudaMemcpy(hist,flux,sizeof(hist),cudaMemcpyDeviceToHost));
 double F=0;for(auto v:hist)F+=v;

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
 printf("%.2f %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",t*dt,sqrt(tr*h/125),sqrt(tot*h/125),sqrt(core/125)/h,sqrt(vel*h/125),E[0],E[1],E[2],K,G,V,F/125);fflush(stdout);
 if(!isfinite(tot))return 3;
 }
 step<<<dim3((n+127)/128,125),128>>>(a,b,n,h,dt,!t);swap(a,b);
 }
}
