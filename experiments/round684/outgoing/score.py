import numpy as np
from pathlib import Path
for name in ['gaussian_1e-05','boost','weak_1e-05']:
 p=Path('fast_'+name+'.txt')
 if not p.stat().st_size:continue
 d=np.loadtxt(p)
 assert np.isfinite(d).all() and np.array_equal(d[:2001,0],np.arange(2001)) and np.all(np.diff(d[2000:,0])==500)
 b=Path(name+'.txt')
 if b.stat().st_size:
  e=np.loadtxt(b);n=min(len(e),len(d))
  print(name,n,'serial comparison',np.max(abs(d[:n]-e[:n]),0))
 if d[-1,0]<200000:continue
 if name.startswith('gaussian'):
  x=d[d[:,0]%5000==0]
  r=np.median(d[(d[:,0]>=30000)&(d[:,0]<=40000),6])
  z=np.convolve(x[:,6]/r,np.ones(20)/20,'valid')
  print(name,d[-1,0],r*4*np.pi,z[-1],next(iter(x[19:,0][(x[19:,0]>100000)&(z<.9)]),None))
 else:
  x=d[d[:,0]%5000==0]
  r=np.median(x[1:5,6])
  print(name,d[-1,0],r*4*np.pi,x[-1,6]/r,next(iter(x[5:,0][x[5:,6]<.99*r]),None))
