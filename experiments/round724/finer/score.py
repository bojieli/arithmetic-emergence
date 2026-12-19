import numpy as np
from pathlib import Path
prev=np.array([.02357053,.03991874,.01977678,.03115768])
for n in [2000]:
 files=[Path(f'{j}_{n}.dat') for j in ('00','01','10','20','21','30','40')]
 if not all(p.exists() and p.stat().st_size==1275000 for p in files):
  print(n,'pending');continue
 a=np.stack([np.fromfile(p).reshape(51,25,125) for p in files])
 assert np.isfinite(a).all()
 pairs=[(0,3),(1,4),(2,5),(2,6)]
 for j,k in pairs:assert np.array_equal(a[j,0],a[k,0])
 rms=np.array([np.sqrt(np.mean((a[j]-a[k])**2)/np.mean(a[k,0]**2)) for j,k in pairs])
 print(n,'Sdiag Sproduct Hlabel Hmean',rms,'shrinking',rms<prev,'Hlabel better',rms[2]<rms[3],'gate',max(rms[:3])<.05 and np.all(rms[:3]<prev[:3]) and rms[3]>=1.5*rms[2])
 prev=rms
