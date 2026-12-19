import numpy as np
for s in range(3):
 old=np.inf
 for h in ('.008','.004','.002','.001'):
  t=np.stack([np.fromfile(f'{s}_{i}_{h}.dat').reshape(201,20,125) for i in range(3)])
  assert np.isfinite(t).all() and np.array_equal(t[:,0],np.broadcast_to(t[0,0],t[:,0].shape))
  err=t[:2]-t[2]
  r=np.sqrt(np.mean(err**2,axis=(1,2,3))/np.mean(t[0,0]**2))
  print(s,h,r,'decreasing',r[0]<old,'gates',r[0]<.05 and r[1]>.1,'peak displacement',abs(t).max())
  old=r[0]
