from panel import run
from pathlib import Path
import subprocess as sp,numpy as np
s=Path('sim.cu').read_text()
s=s.replace('__constant__ double dprof','__constant__ double mat[9];\n__constant__ double dprof')
s=s.replace(' T t=seed*s+a*cs[z];',''' double d[3]={double(dx),double(dy),double(dw)},angle=0.;
 for(int i1=0;i1<3;i1++) for(int j1=0;j1<3;j1++) angle+=mat[3*i1+j1]*d[i1]*d[j1];
 angle/=fmax(1.,rr*rr);
 T t=a*(cos(angle)*cs[z]-sin(angle)*sn[z]);''').replace('m*a*sn[z]','m*a*(cos(angle)*sn[z]+sin(angle)*cs[z])')
s=s.replace(' CK(cudaMemcpyToSymbol(dprof',''' double h[9]; FILE*fi=fopen("mat.bin","rb");if(!fi||fread(h,8,9,fi)!=9)return 2;fclose(fi);
 CK(cudaMemcpyToSymbol(mat,h,sizeof(h)));
 CK(cudaMemcpyToSymbol(dprof''')
Path('phase.cu').write_text(s)
sp.run(['/usr/local/cuda/bin/nvcc','-O3','-arch=native','phase.cu','-o','phase'],check=True)
for strength in [.25,1]:
 for i in range(379+int(__import__("os").environ.get("PART","0")),383,int(__import__("os").environ.get("NJOB","1"))):
  v=np.random.default_rng(i).normal(size=(3,3));v+=v.T.copy();v-=np.eye(3)*np.trace(v)/3
  v*=strength*np.sqrt(7.5)/np.linalg.norm(v)
  v.tofile('mat.bin')
  for free in [0,1]:
   run('pattern%d_%d_%d'%(strength*100,i,free),3,N=290,free=free,exe='phase')
