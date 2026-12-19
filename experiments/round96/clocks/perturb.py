from pathlib import Path
p=Path('force.cu').read_text()
pre=p[:p.index('__global__ void relax')]
pre=pre.replace('start(int n,int bg,double strength,double norm,double*u,double*p,double*src)','source(int n,double strength,double norm,double*src)').replace('u[j]=p[j]=((x+y+z)%2?-A:A)*bg;','')
pre+=p[p.index('__device__ double reduce'):p.index('template<bool sample>')]
pre+=p[p.index('__global__ void collapse'):p.index('__global__ void observe')]
Path('taylor.cu').write_text(pre+Path('expand.inc').read_text())
