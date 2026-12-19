import sys
from pathlib import Path
import numpy as np
out=Path('offsets');out.mkdir(exist_ok=True)
for row in (Path(sys.argv[1])/'plan').read_text().splitlines():
 gpu,tag,T,h,dt,v,b,linear,pad=row.split()
 T=int(T);h=float(h);v=float(v)
 p=Path(sys.argv[1])/(tag+'.bin')
 if not p.exists():continue
 n=round(240/h);a=np.memmap(p,dtype=float,mode='r')
 t=np.arange(T+1);cent=h*np.floor(t*v/h+.5)
 raw=a[-(T+1)*(2*n+1)*10:].reshape(T+1,2*n+1,10)
 field=raw[:,:,5]+1j*raw[:,:,6]
 def probe(Z):
  q=(v*t+Z*np.sqrt(1-v*v)-cent)/h
  j=np.floor(q).astype(int);u=q-j
  ans=0.
  for k in range(-3,5):
   w=np.prod([(u-l)/(k-l) for l in range(-3,5) if l!=k],axis=0)
   ans+=w*field[t,n+j+k]
  return ans
 np.savez_compressed(out/(sys.argv[2]+tag+'.npz'),q=np.stack([probe(z) for z in range(-8,9)]))
