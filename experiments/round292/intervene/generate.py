from pathlib import Path
s=Path('original.cu').read_text().replace('double gamma,K,H,f0,f1;','double gamma,K,H,f0,f1,keep;')
s=s.replace('void evolve(Run r,','void evolve(Run r,const double*mean,')
s=s.replace('F[i]-L(r,F,i)/filterden);','F[i]-L(r,F,i)/filterden-mean[blockIdx.y]);')
s=s.replace('__global__ void evolve','''__global__ void reduceMean(Run r,const double *input,double *out,int length,bool final){
    int j=blockIdx.x*blockDim.x+threadIdx.x;
    int row=blockIdx.y;
    const double *v=input+row*length;
    double a=j<length?v[j]:0.;
    for(int d=16;d>=1;d/=2)a+=__shfl_down_sync(0xffffffff,a,d);
    __shared__ double warp[8];
    int t=threadIdx.x;
    if(t%32==0)warp[t/32]=a;
    __syncthreads();
    if(t<32){
        double sum=t<8?warp[t]:0.;
        for(int d=16;d>=1;d/=2)sum+=__shfl_down_sync(0xffffffff,sum,d);
        if(t==0)out[row*gridDim.x+blockIdx.x]=final?(1.-r.keep)*sum/r.N:sum;
    }
}
__global__ void evolve''')
s=s.replace('double *x,*p,*s,*b,*F,*E;','double *x,*p,*s,*b,*F,*E,*partial,*mean;')
s=s.replace('int N=r.N,G=(N+63)/64;','int N=r.N,G=(N+63)/64,blocks=(N+255)/256;if(blocks>256)exit(4);')
s=s.replace('CK(cudaMalloc(&y,','CK(cudaMalloc(&partial,12*blocks*sizeof(double)));CK(cudaMalloc(&mean,12*sizeof(double)));\n   CK(cudaMalloc(&y,')
s=s.replace('evolve<<<grid,64,0,stream>>>(r,','''reduceMean<<<dim3(blocks,12),256,0,stream>>>(r,F,partial,N,false);
         reduceMean<<<dim3(1,12),256,0,stream>>>(r,partial,mean,blocks,true);
         evolve<<<grid,64,0,stream>>>(r,mean,''')
s=s.replace('CK(cudaFree(y));','CK(cudaFree(y));CK(cudaFree(partial));CK(cudaFree(mean));')
s=s.replace('scanf("%d%d%d%lf",&r.id,&r.n,&r.N,&r.gamma)==4','scanf("%d%d%d%lf%lf",&r.id,&r.n,&r.N,&r.gamma,&r.keep)==5')
Path('triad.cu').write_text(s)
