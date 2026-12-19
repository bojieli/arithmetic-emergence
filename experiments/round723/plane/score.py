import numpy as np
from pathlib import Path
prev=np.ones(4)*np.inf
for n in [125,250,500,1000]:
 files=[Path(f'{j}_{n}.dat') for j in ('00','01','10','20','21','30','40','50')]
 if not all(p.exists() and p.stat().st_size==1275000 for p in files):
  print(n,'pending');continue
 a=np.stack([np.fromfile(p).reshape(51,25,125) for p in files])
 assert np.isfinite(a).all() and np.array_equal(a[6],a[7])
 pairs=[(0,3),(1,4),(2,5),(2,6)]
 for j,k in pairs:assert np.array_equal(a[j,0],a[k,0])
 rms=np.array([np.sqrt(np.mean((a[j]-a[k])**2)/np.mean(a[k,0]**2)) for j,k in pairs])
 print(n,'Sdiag Sproduct Hlabel Hmean',rms,'shrinking',rms<prev,'Hlabel better',rms[2]<rms[3],'gate',max(rms[:3])<.1)
 prev=rms
