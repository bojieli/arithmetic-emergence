from pathlib import Path
k=Path('kernel.cu').read_text()
t=k[:k.index('__device__ int signedcoord')]
t=t.replace('dt=.2','chi=.30901699437494745')
t=t.replace('int m,n,N,steps,top,X;double g,amp,q,v,width;Z prev,cell[5];','int m,n,N,d;double g,h,e,k,H,alpha;')
t+=Path('field.inc').read_text()
t+=k[k.index('__device__ double reduce'):k.index('__global__ void profile')]
t+=Path('read.inc').read_text()
t+=k[k.index('__global__ void sumrows'):k.index('void observe')].replace('k>=20','k>=F-2')
t+=Path('main.inc').read_text()
Path('clock.cu').write_text(t)
