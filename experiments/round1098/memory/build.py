from pathlib import Path
s=Path('../../round1091/memory/refine.cu').read_text().replace('#include <cstdio>','#include <cstdio>\n#include <cublas_v2.h>')
s=s[:s.index('__constant__')]+'''__global__ void square(double *a,double *u,int N){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i<N)u[i]=a[i]*(2+a[i]);
}
'''+s[s.index('__global__ void step'):]
s=s.replace('bool lin,double *save','const double* force,double *save')
s=s[:s.index(' double z=0;')]+''' double f=lap-.5*(1+x)*force[i];
'''+s[s.index(' double next='):]
s=s.replace('int main(){','int main(int argc,char**argv){').replace('fopen("inputs.bin"','fopen(argv[1]')
s=s.replace('int ids[625];double w[5],','double K[125*125],').replace('fread(ids,4,625,f)!=625||fread(w,8,5,f)!=5','fread(K,8,125*125,f)!=125*125')
s=s[:s.index(' gpu(cudaMemcpyToSymbol')]+''' double *op,one=1,zero=0;
 gpu(cudaMalloc(&op,sizeof(K)));gpu(cudaMemcpy(op,K,sizeof(K),cudaMemcpyHostToDevice));
 cublasHandle_t handle;
 if(cublasCreate(&handle))return 2;
'''+s[s.index(' char mode'):]
s=s.replace('double *a,*b,*s;', 'double *a,*b,*s,*u,*force;gpu(cudaMalloc(&u,8*N));gpu(cudaMalloc(&force,8*N));')
s=s.replace('   step<<<','''   square<<<(N+255)/256,256>>>(a,u,N);
   if(cublasDgemm(handle,CUBLAS_OP_N,CUBLAS_OP_N,n,125,125,&one,u,n,op,125,&zero,force,n))return 3;
   step<<<''').replace('dt,t==0,lin,','dt,t==0,force,')
s=s.replace('for(int j=0;j<5;j++){','for(int j=0;j<125;j++){').replace('obs[ids[5*k+j]*n+r]; z+=w[j]','obs[j*n+r]; z+=K[125*k+j]')
s=s.replace('gpu(cudaFree(s));','gpu(cudaFree(s));gpu(cudaFree(u));gpu(cudaFree(force));')
Path('dense.cu').write_text(s)
