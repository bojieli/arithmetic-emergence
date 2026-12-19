#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <vector>
#define CK(q) do{auto e=(q);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__constant__ int idx[625];
__global__ void step(const double*a,double*b,const double*d,int n,const unsigned char*map,double h,int it,double*o,int stride){
 int p=blockIdx.x,i=threadIdx.x;if(i>=125)return;
 int X=p/n/n,Y=p/n%n,Z=p%n,k=p*125;double x=a[k+i];
 double f=4*x*(2+x);
 for(int j=1;j<5;j++){double v=a[k+idx[5*i+j]];f-=v*(2+v);}
 double lap=0;
 int D=n*n*n;
 for(int j=0;j<3;j++){
  int u=j==0?X:(j==1?Y:Z),stride=j==0?n*n:(j==1?n:1);
  int l=p+(u==0?n-1:-1)*stride,r=p+(u==n-1?1-n:1)*stride;
  lap+=d[map[(2-j)*D+p]*125+i]*(a[125*r+i]-x)+d[map[(2-j)*D+l]*125+i]*(a[125*l+i]-x);
 }
 double g=.04*(lap-h*h*(1+x)*f/16);
 b[k+i]=it?2*x-b[k+i]+g:x+.5*g;
 if(it%stride==0&&X%(n/4)==0&&Y%(n/4)==0&&Z%(n/4)==0)o[8000*(it/stride)+125*((X/(n/4)*4+Y/(n/4))*4+Z/(n/4))+i]=x;
}
int main(int argc,char**argv){
 int n=atoi(argv[1]),mode=atoi(argv[2]),I[625];double h=10./n,v[125];
 int nt=5*n,stride=5*n/32,D=n*n*n;
 std::vector<unsigned char>m(3*D);unsigned char*map;
 std::vector<double>x((size_t)D*125),r(15625),s((nt/stride+1)*8000);
 if(fread(I,4,625,stdin)!=625||fread(v,8,125,stdin)!=125||fread(r.data(),8,15625,stdin)!=15625)return 3;
 if(mode>100){if(fread(m.data(),1,m.size(),stdin)!=m.size())return 4;}
 else for(auto &u:r)u=mode==0?.88941*.88941:mode==1?.712768189823743*.712768189823743:.9495;
 for(int p=0;p<D;p++){
  double w=cos(2*M_PI*(p/n/n)/n)*cos(2*M_PI*(p/n%n)/n)*cos(2*M_PI*(p%n)/n);
  for(int i=0;i<125;i++)x[p*125+i]=v[i]*w;
 }
 CK(cudaMalloc(&map,m.size()));CK(cudaMemcpy(map,m.data(),m.size(),cudaMemcpyHostToDevice));
 double*a,*b,*o,*d;CK(cudaMalloc(&a,x.size()*8));CK(cudaMalloc(&b,x.size()*8));CK(cudaMalloc(&o,s.size()*8));CK(cudaMalloc(&d,r.size()*8));CK(cudaMemcpy(a,x.data(),x.size()*8,cudaMemcpyHostToDevice));CK(cudaMemcpy(d,r.data(),r.size()*8,cudaMemcpyHostToDevice));CK(cudaMemcpyToSymbol(idx,I,sizeof(I)));
 for(int it=0;it<=nt;it++){step<<<D,128>>>(a,b,d,n,map,h,it,o,stride);std::swap(a,b);}
 CK(cudaMemcpy(s.data(),o,s.size()*8,cudaMemcpyDeviceToHost));fwrite(s.data(),8,s.size(),stdout);
}
