from pathlib import Path
s=Path('../../round673/open/cube.cpp').read_text()
head=s[:s.index(' auto stencil')]
kernel=r'''
__constant__ int edges[125][5];
#define CUDA(x) do{cudaError_t e=(x);if(e!=cudaSuccess){fprintf(stderr,"%s at %d\n",cudaGetErrorString(e),__LINE__);exit(1);}}while(0)
template<bool read> __global__ void step(const double *a,double *b,int N,double h,double dt,int it,const double *aux,double *out){
 int n=N+1,n2=n*n,D=n*n2,c=blockIdx.y,p=blockIdx.x*blockDim.x+threadIdx.x;
 const double *u=a+D*c;double *old=b+D*c;
 int i=p/n2,j=p/n%n,k=p%n;
 double ih=1/(12*h*h);
 double val[8]={};
 if(p<D){
 const double *g=aux,*wt=g+D,*rr=wt+D,*ell=rr+D,*mask=ell+D,*inv=mask+D,*lamb=inv+D;
''' +s[s.index(' auto stencil'):s.index(' int every=')]+r'''
 double lap=stencil(u+p,i,j,k);
 double x=u[p],m=0;
 auto sq=[](double z){return z*(2+z);};
 m=4*sq(x);
 for(int t=1;t<5;t++)m-=sq(a[edges[c][t]*D+p]);
 m*=.125;
 double f=lap-mask[p]*x-.5*(1+x)*m;
''' +s[s.index('     if(read){'):s.index('   };\n   for(int i=')]+r'''
 }
 if(read){
  __shared__ double rows[8][8];
  int lane=threadIdx.x%32,w=threadIdx.x/32;
  for(int q=0;q<8;q++){
   double x=val[q];
   for(int offset=16;offset;offset/=2)x+=__shfl_down_sync(0xffffffff,x,offset);
   if(!lane)rows[q][w]=x;
  }
  __syncthreads();
  if(threadIdx.x<8){
   double z=0;for(int k=0;k<8;k++)z+=rows[threadIdx.x][k];
   atomicAdd(out+threadIdx.x,z);
  }
 }
}
'''
for q,name in enumerate(['E50','E100','Eall','mu','mu100','quad','rad','am']):
 kernel=kernel.replace(name+'+=','val['+str(q)+']+=')
kernel=kernel.replace('pos(round(100/h),0,0)','int(round(100/h))*n2')
main=r'''
 if(linear||C!=125||D>17000000)return 4;
 double *x,*y,*aux,*out;
 size_t bytes=a.size()*sizeof(double);
 CUDA(cudaMalloc(&x,bytes));CUDA(cudaMalloc(&y,bytes));CUDA(cudaMalloc(&aux,7*D*8));CUDA(cudaMalloc(&out,64));
 CUDA(cudaMemcpyToSymbol(edges,ids,sizeof(ids)));
 CUDA(cudaMemcpy(x,a.data(),bytes,cudaMemcpyHostToDevice));CUDA(cudaMemcpy(y,b.data(),bytes,cudaMemcpyHostToDevice));
 int z=0;for(auto field:{&g,&wt,&rr,&ell,&mask,&inv,&lamb}){CUDA(cudaMemcpy(aux+D*z++,field->data(),D*8,cudaMemcpyHostToDevice));}
 dim3 blocks((D+255)/256,C);
 int every=round(50/dt);
 for(int it=0;it<=round(T/dt);it++){
  if(it%every==0){
   CUDA(cudaMemset(out,0,64));
   step<true><<<blocks,256>>>(x,y,N,h,dt,it,aux,out);
   double v[8];CUDA(cudaMemcpy(v,out,64,cudaMemcpyDeviceToHost));
   for(double q:v)if(!isfinite(q))return 5;
   printf("%.9g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.6g\n",it*dt,v[0],v[1],v[2],v[3],v[4],v[5]/max(v[6],1e-30),sqrt(max(0.,v[7]-v[3]*v[3])),chrono::duration<double>(chrono::steady_clock::now()-time0).count());fflush(stdout);
  }else step<false><<<blocks,256>>>(x,y,N,h,dt,it,aux,out);
  swap(x,y);
 }
}
'''
Path('cube.cu').write_text('#include <cuda_runtime.h>\n'+head.replace('int main',kernel+'int main')+main)
