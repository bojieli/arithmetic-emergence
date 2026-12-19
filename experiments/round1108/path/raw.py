import numpy as np
from pathlib import Path
base=Path('/tmp/r1103')
out=Path('raw');out.mkdir(exist_ok=True)
for listname in ('plan','extra','follow','more'):
 for row in (base/listname).read_text().splitlines():
  gpu,tag,T,h,dt,v,b,linear,pad=row.split()
  T=int(T);h=float(h);v=float(v)
  a=np.memmap(base/(tag+'.bin'),dtype=float,mode='r')
  n=round(240/h)
  raw=a[-(T+1)*(2*n+1)*5:].reshape(T+1,2*n+1,5)
  t=np.arange(T+1);q=raw[:,:,0]+1j*raw[:,:,1]
  I=abs(q)**2
  x=np.sum(I*np.arange(-n,n+1),axis=1)/np.sum(I,axis=1)
  j=n+np.floor(x).astype(int)
  assert min(j)>=3 and max(j)<=2*n-4
  u=x-np.floor(x)
  # Neville interpolation independent of archived Lagrange weights.
  V=[q[t,j+k] for k in range(-3,5)]
  for d in range(1,8):
   V=[((k+d-u)*V[k+3]+(u-k)*V[k+4])/d for k in range(-3,5-d)]
  z=h*(x+np.floor(t*v/h+.5))
  np.savez_compressed(out/(tag+'.npz'),z=z,q=V[0])
