#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <vector>
#define CK(q) do{auto e=(q);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ int idx[625];
__global__ void step(const double*a,double*b,const double*d,int n,int mode,double h,int it,double*o,int stride){
 int p=blockIdx.x,i=threadIdx.x;if(i>=125)return;
 int X=p/n,Y=p%n,k=p*125;double x=a[k+i];
 double f=4*x*(2+x);
 for(int j=1;j<5;j++){double v=a[k+idx[5*i+j]];f-=v*(2+v);}
 int u=mode==1?X+Y:X,v=mode==1?X+Y+1:Y;
 auto w=[&](int t){return d[(mode>=2?0:t%125)*125+i];};
 double lap=w(u)*(a[(((X+1)%n)*n+Y)*125+i]-x)+w(u+124)*(a[(((X+n-1)%n)*n+Y)*125+i]-x)
 +w(v)*(a[(X*n+(Y+1)%n)*125+i]-x)+w(v+124)*(a[(X*n+(Y+n-1)%n)*125+i]-x);
 double g=.04*(lap-h*h*(1+x)*f/16);
 b[k+i]=it?2*x-b[k+i]+g:x+.5*g;
 if(it%stride==0&&X%(n/5)==0&&Y%(n/5)==0)o[3125*(it/stride)+125*(X/(n/5)*5+Y/(n/5))+i]=x;
}
int main(int argc,char**argv){
 int n=atoi(argv[1]),mode=atoi(argv[2]),cross=atoi(argv[3]),I[625];double h=10./n,v[125],diag[125];
 int nt=10*n,stride=n/10;
 // at N125 and 250 use spacing .4 so that dt divides sample time
 stride=n/5;
 std::vector<double>x(n*n*125),r(15625),s((nt/stride+1)*3125);
 if(fread(I,4,625,stdin)!=625||fread(v,8,125,stdin)!=125||fread(r.data(),8,15625,stdin)!=15625||fread(diag,8,125,stdin)!=125)return 3;
 double mean=0;for(double t:diag)mean+=t/125;
 for(int i=0;i<125;i++)if(mode>=2)r[i]=mode==2?pow(.712768189823743,2):mode==3?diag[i]:mean;
 for(int p=0;p<n*n;p++)for(int i=0;i<125;i++)x[p*125+i]=v[i]*(cross?cos(2*M_PI*(p/n)/n)*cos(4*M_PI*(p%n)/n):cos(2*M_PI*(p/n+p%n)/n));
 double*a,*b,*o,*d;CK(cudaMalloc(&a,x.size()*8));CK(cudaMalloc(&b,x.size()*8));CK(cudaMalloc(&o,s.size()*8));CK(cudaMalloc(&d,r.size()*8));CK(cudaMemcpy(a,x.data(),x.size()*8,cudaMemcpyHostToDevice));CK(cudaMemcpy(d,r.data(),r.size()*8,cudaMemcpyHostToDevice));CK(cudaMemcpyToSymbol(idx,I,sizeof(I)));
 for(int it=0;it<=nt;it++){step<<<n*n,128>>>(a,b,d,n,mode,h,it,o,stride);std::swap(a,b);}
 CK(cudaMemcpy(s.data(),o,s.size()*8,cudaMemcpyDeviceToHost));fwrite(s.data(),8,s.size(),stdout);
}
