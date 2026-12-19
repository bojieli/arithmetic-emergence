import numpy as np
from pathlib import Path
out=Path('vectors');out.mkdir(exist_ok=True)
for p in sorted(Path('/public-tools/r1092/stable').glob('*_900_*.npz')):
 dest=out/p.name
 if dest.exists():continue
 r=np.load(p)
 assert float(r['s20'])>0
 track=r['track']
 x=track[0];raw=np.load(p.parent.parent/p.name);z=raw['z'];W=raw['W'];h=z[1]-z[0]
 j=np.rint(x/h).astype(int)+len(z)//2
 u=(x-z[j])/h
 w=0.
 for l in range(-3,4):
  a=np.prod([(u-m)/(l-m) for m in range(-3,4) if l!=m],axis=0)
  w+=a[:,None]*W[np.arange(len(j)),:,j+l]
 amp=np.linalg.norm(w,axis=1)
 corr=np.sum(w[1:]*w[:-1].conj(),axis=1)/(amp[1:]*amp[:-1])
 assert np.max(abs(np.angle(corr).cumsum()-track[2,1:]))<1e-10
 np.savez_compressed(dest,w=w)
