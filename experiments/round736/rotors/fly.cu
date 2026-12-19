#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#ifndef CPU
#include <cuda_runtime.h>
#define CK(q) do{auto e=(q);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
#define DEVICE __device__
#define KERNEL __global__
#define CONSTANT __constant__
#else
#define DEVICE
#define CONSTANT
#endif
constexpr int C=125, taps=250;
CONSTANT int idx[625];
CONSTANT double re[C],im[C];
DEVICE inline void update(const double*a,double*b,const double*d,int n,int l,double h,double ratio,int it,int p,int i){
 int k=p*C;
 double x=a[k+i],f=4*x*(2+x);
 for(int j=1;j<5;j++){double v=a[k+idx[5*i+j]];f-=v*(2+v);}
 double lap=d[p%l*C+i]*(a[((p+1)%n)*C+i]-x)+d[(p+l-1)%l*C+i]*(a[((p+n-1)%n)*C+i]-x);
 double g=ratio*ratio*(lap-h*h*(1+x)*f/16);
 b[k+i]=it?2*x-b[k+i]+g:x+ratio*h*b[k+i]+.5*g;
}
DEVICE inline void project(const double*a,int n,double*out,int tap){
 int k=tap*(n/taps)*C;
 double x=0,y=0;
 for(int i=0;i<C;i++){x+=re[i]*a[k+i];y-=im[i]*a[k+i];}
 out[2*tap]=x*(2./C);out[2*tap+1]=y*(2./C);
}
#ifndef CPU
KERNEL void step(const double*a,double*b,const double*d,int n,int l,double h,double ratio,int it){
 int p=blockIdx.x,i=threadIdx.x;if(i<C)update(a,b,d,n,l,h,ratio,it,p,i);
}
KERNEL void readout(const double*a,int n,double*out){
 int t=threadIdx.x+blockIdx.x*blockDim.x;
 if(t<taps)project(a,n,out,t);
}
#endif
int main(int argc,char**argv){
 if(argc<4)return 1;
 double h=atof(argv[1]),kap=atof(argv[2]),width=atof(argv[3]),amp=argc>4?atof(argv[4]):1e-5;
 double ratio=argc>5?atof(argv[5]):.5;
 int n=lround(160/h),stride=lround(1.024/(ratio*h)),nt=80*stride,l,I[625];double R[C],J[C];
 if(fread(&l,4,1,stdin)!=1||fread(I,4,625,stdin)!=625||fread(R,8,C,stdin)!=C||fread(J,8,C,stdin)!=C||n%l||n%taps||fabs(stride*ratio*h-1.024)>1e-8)return 2;
 l=n;std::vector<double>x(n*C),v(n*C),r(l*C),s(81*taps*2);
 double w[15625];unsigned char path[80000];FILE*fp=fopen("label.bin","rb");if(!fp||fread(w,8,15625,fp)!=15625||fseek(fp,80000*atoi(argv[6]),SEEK_CUR)||fread(path,1,n,fp)!=n)return 3;
 for(int p=0;p<n;p++)for(int i=0;i<125;i++)r[p*125+i]=w[path[p]*125+i];
 for(int p=0;p<n;p++){
   double pos=p*h-80,g=amp*exp(-.5*pos*pos/(width*width)),a=g*cos(kap*pos),b=g*sin(kap*pos);
   for(int i=0;i<C;i++){x[p*C+i]=R[i]*a+J[i]*b;v[p*C+i]=.55*(R[i]*b-J[i]*a);}
 }
 double *a,*b,*d,*o;
#ifndef CPU
 CK(cudaMalloc(&a,x.size()*8));CK(cudaMalloc(&b,v.size()*8));CK(cudaMalloc(&d,r.size()*8));CK(cudaMalloc(&o,s.size()*8));
 CK(cudaMemcpy(a,x.data(),x.size()*8,cudaMemcpyHostToDevice));CK(cudaMemcpy(b,v.data(),v.size()*8,cudaMemcpyHostToDevice));CK(cudaMemcpy(d,r.data(),r.size()*8,cudaMemcpyHostToDevice));
 CK(cudaMemcpyToSymbol(idx,I,sizeof(I)));CK(cudaMemcpyToSymbol(re,R,sizeof(R)));CK(cudaMemcpyToSymbol(im,J,sizeof(J)));
#else
 a=x.data();b=v.data();d=r.data();o=s.data();
 std::copy(I,I+625,idx);std::copy(R,R+C,re);std::copy(J,J+C,im);
#endif
 for(int it=0;it<=nt;it++){
    double* out=o+(it/stride)*taps*2;
#ifndef CPU
    if(it%stride==0)readout<<<2,128>>>(a,n,out);
    step<<<n,128>>>(a,b,d,n,l,h,ratio,it);
#else
    if(it%stride==0)for(int t=0;t<taps;t++)project(a,n,out,t);
    for(int p=0;p<n;p++)for(int i=0;i<C;i++)update(a,b,d,n,l,h,ratio,it,p,i);
#endif
    std::swap(a,b);
 }
#ifndef CPU
 CK(cudaGetLastError());CK(cudaMemcpy(s.data(),o,s.size()*8,cudaMemcpyDeviceToHost));
#endif
 return fwrite(s.data(),8,s.size(),stdout)==s.size()?0:4;
}
