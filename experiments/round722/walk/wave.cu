#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <vector>
#define CK(q) do{auto e=(q);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ int idx[625];
__global__ void step(const double*a,double*b,const double*d,int n,int l,double h,int it,double*o,int stride){
 int p=blockIdx.x,i=threadIdx.x;if(i>=125)return;
 int k=p*125;double x=a[k+i];
 double f=4*x*(2+x);
 for(int j=1;j<5;j++){double v=a[k+idx[5*i+j]];f-=v*(2+v);}
 double lap=d[p%l*125+i]*(a[((p+1)%n)*125+i]-x)+d[(p+l-1)%l*125+i]*(a[((p+n-1)%n)*125+i]-x);
 double g=.25*(lap-h*h*(1+x)*f/16);
 b[k+i]=it?2*x-b[k+i]+g:x+.5*g;
 if(it%stride==0&&p%(n/20)==0)o[2500*(it/stride)+125*(p/(n/20))+i]=x;
}
int main(int argc,char**argv){
 double h=atof(argv[1]);int n=lround(20/h),nt=lround(80/h),stride=lround(.4/h),l,I[625];double v[125];
 if(fread(&l,4,1,stdin)!=1||fread(I,4,625,stdin)!=625||fread(v,8,125,stdin)!=125||n%20)return 2;
 l=n;std::vector<double>x(n*125),r(l*125),s((nt/stride+1)*2500);
 double speeds[125];int map[15625],path[20000];
 if(fread(speeds,8,125,stdin)!=125||fread(map,4,15625,stdin)!=15625||fread(path,4,20000,stdin)!=20000)return 3;
 for(int j=0;j<n;j++)for(int i=0;i<125;i++)r[j*125+i]=speeds[map[path[j]*125+i]];
 for(int p=0;p<n;p++)for(int i=0;i<125;i++)x[p*125+i]=v[i]*sin(4*M_PI*p/n)*pow(cos(M_PI*p/n),8);
 double*a,*b,*o,*d;CK(cudaMalloc(&a,x.size()*8));CK(cudaMalloc(&b,x.size()*8));CK(cudaMalloc(&o,s.size()*8));CK(cudaMalloc(&d,r.size()*8));CK(cudaMemcpy(a,x.data(),x.size()*8,cudaMemcpyHostToDevice));CK(cudaMemcpy(d,r.data(),r.size()*8,cudaMemcpyHostToDevice));CK(cudaMemcpyToSymbol(idx,I,sizeof(I)));
 for(int it=0;it<=nt;it++){step<<<n,128>>>(a,b,d,n,l,h,it,o,stride);std::swap(a,b);}
 CK(cudaMemcpy(s.data(),o,s.size()*8,cudaMemcpyDeviceToHost));fwrite(s.data(),8,s.size(),stdout);
}
