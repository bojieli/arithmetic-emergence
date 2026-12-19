from pathlib import Path
s=Path('original.cu').read_text()
s=s[:s.index('__global__ void step')]+Path('paired_kernel.cu').read_text()
orig=Path('original.cu').read_text()
s=s.replace('double*p,int b){','double*p,int b,double amp){').replace('double*u,int a){','double*u,int a,double amp){')
s=s.replace('.01*C','amp*.01*C')
s+="""
int main(int argc,char**argv){
 int q=atoi(argv[1]),wide=atoi(argv[4]);
 double Acoef=atof(argv[2]),Bcoef=atof(argv[3]);
"""+orig[orig.index(' double c[50]'):orig.index(' for(int a=-1;')]
s=s.replace('double *u,*p,*drive;', 'double *u,*p,*d,*v,*drive;').replace('a:{&u,&p}', 'a:{&u,&p,&d,&v}')
s+="""
 int *guard;OK(cudaMalloc(&guard,sizeof(int)));OK(cudaMemset(guard,0,sizeof(int)));
 for(int a=-1;a<=2;a++)for(int b=-1;b<=2;b++){
  if(!wide&&(!a||!b))continue;
  seed<<<(K+255)/256,256>>>(u,p,b,Bcoef);
  OK(cudaMemset(d,0,8ULL*K));OK(cudaMemset(v,0,8ULL*K));
  for(int t=0;t<256;t++){
   if(t==2&&a>=0)addA<<<(K+255)/256,256>>>(u,a,Acoef);
   paired<<<(K+255)/256,256>>>(u,p,d,v,drive,2*(t>=32?1:.5-.5*cos(pi*t/32)),q,guard);swap(p,u);swap(d,v);
   measure<<<1,128>>>(u,d,out+t*61);
  }
  OK(cudaMemcpy(obs.data(),out,256*61*sizeof(Read),cudaMemcpyDeviceToHost));
  fwrite(obs.data(),sizeof(Read),obs.size(),stdout);fflush(stdout);
 }
 int fail=0;OK(cudaMemcpy(&fail,guard,sizeof(int),cudaMemcpyDeviceToHost));
 fprintf(stderr,"guard %d\\n",fail);if(fail)exit(7);
}
"""
Path('paired.cu').write_text(s)
