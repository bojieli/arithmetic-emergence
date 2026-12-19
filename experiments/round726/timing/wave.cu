#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <vector>
#define CK(q) do{auto e=(q);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ int idx[625];
__global__ void step(const double*a,double*b,const double*d,int n,int l,double h,int it,double*o,int stride){
 int p=blockIdx.x,i=threadIdx.x;if(i>=125)return;
 int j=blockIdx.y;int k=p*125;a+=j*125*n;b+=j*125*n;double x=a[k+i];
 double f=4*x*(2+x);
 for(int j=1;j<5;j++){double v=a[k+idx[5*i+j]];f-=v*(2+v);}
 double lap=d[p%l*125+i]*(a[((p+1)%n)*125+i]-x)+d[(p+l-1)%l*125+i]*(a[((p+n-1)%n)*125+i]-x);
 double g=.25*(lap-h*h*(1+x)*f/16);
 b[k+i]=it?2*x-b[k+i]+g:x+.5*g;
 if(it%stride==0&&p==0)o[1500*(it/stride)+125*j+i]=x;
}
int main(int argc,char**argv){
 double h=atof(argv[1]);int n=lround(20/h),nt=lround(320/h),stride=lround(.4/h),l,I[625];double v[375];
 if(fread(&l,4,1,stdin)!=1||fread(I,4,625,stdin)!=625||fread(v,8,375,stdin)!=375||n%l||n%20)return 2;
 std::vector<double>x(n*1500),r(l*125),s((nt/stride+1)*1500);
 if(fread(r.data(),8,r.size(),stdin)!=r.size())return 3;
 for(int j=0;j<12;j++)for(int p=0;p<n;p++)for(int i=0;i<125;i++)x[(j*n+p)*125+i]=v[(j/4)*125+i]*cos(2*M_PI*(j%4)*p/n);
 double*a,*b,*o,*d;CK(cudaMalloc(&a,x.size()*8));CK(cudaMalloc(&b,x.size()*8));CK(cudaMalloc(&o,s.size()*8));CK(cudaMalloc(&d,r.size()*8));CK(cudaMemcpy(a,x.data(),x.size()*8,cudaMemcpyHostToDevice));CK(cudaMemcpy(d,r.data(),r.size()*8,cudaMemcpyHostToDevice));CK(cudaMemcpyToSymbol(idx,I,sizeof(I)));
 for(int it=0;it<=nt;it++){step<<<dim3(n,12),128>>>(a,b,d,n,l,h,it,o,stride);std::swap(a,b);}
 CK(cudaMemcpy(s.data(),o,s.size()*8,cudaMemcpyDeviceToHost));for(int t=0;t<=nt/stride;t++){printf("%g",t*.2);for(int j=0;j<12;j++){double z=0;for(int i=0;i<125;i++)z+=s[t*1500+j*125+i]*v[(j/4)*125+i];printf(" %.15g",z/1.25e-8);}puts("");}
}
