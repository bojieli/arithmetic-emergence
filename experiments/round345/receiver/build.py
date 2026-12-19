from pathlib import Path
s=Path('parent.cu').read_text()
s=s[:s.index('__device__ double wave')]+'''__constant__ double coeff[39];
__global__ void start(double*q,double*p,double A,int mode,double*out){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int w=i/25;if(w>SIDE/2)w-=SIDE;
 double g=0.;
 if(i%25==0)for(int l=0;l<39;l++)g+=coeff[l]*cos(6.283185307179586*l*w/SIDE);
 for(size_t z=0;z<5;z++){
  double u=z==0?g:0.;
  q[z*V+i]=A*u;p[z*V+i]=A*u;
  if(i==0)out[z]=A*u;
  if(i==1000*d)out[z+5]=A*u;
 }
}
'''+s[s.index('__global__ void meanq'):]
s=s.replace('if(!i)out[z]=v;', 'if(!i)out[z]=v;if(i==1000*d)out[z+5]=v;')
s=s.replace('count=5*','count=10*').replace('out+5*(t+1)','out+10*(t+1)')
s=s.replace('int sh[5];','double seq[39];for(int j=0;j<39;j++)if(scanf("%lf",seq+j)!=1)return 3;OK(cudaMemcpyToSymbol(coeff,seq,sizeof(seq)));int sh[5];')
Path('model.cu').write_text(s)
