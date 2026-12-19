from pathlib import Path
s=Path('../../round714/matched/run.cu').read_text()
s=s.replace('__global__ void sample','''__global__ void project(double *u){
#ifdef __CUDACC__
 int r=blockIdx.x*blockDim.x+threadIdx.x;
 if(r>=n)return;
#else
 for(int r=0;r<n;r++)
#endif
 {
  double q=0.;
  for(int i=0;i<125;i++)q+=u[r+i*n];
  q*=.008;
  for(int i=0;i<125;i++)u[r+i*n]-=q;
 }
}
__global__ void sample''')
s=s.replace(' for(int i=0;i<steps;i++){','''#ifdef __CUDACC__
 project<<<(n+127)/128,128>>>(a+N);
 project<<<(n+127)/128,128>>>(b+N);
#else
 project(a+N);project(b+N);
#endif
 for(int i=0;i<steps;i++){''')
s=s.replace('step<<<dim3((n+127)/128,125),128>>>(a,b,dt,!i);','step<<<dim3((n+127)/128,125),128>>>(a,b,dt,!i);\n project<<<(n+127)/128,128>>>(b+N);')
s=s.replace('step(a,b,dt,!i);','step(a,b,dt,!i);project(b+N);')
Path('run.cu').write_text(s)
