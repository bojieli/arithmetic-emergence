from pathlib import Path
from itertools import combinations
import numpy as np
def history(folder,h):
 rows=(folder/'summary.txt').read_text().splitlines()
 assert len(rows)==9 and all(x.split()[4]=='True' for x in rows)
 print(folder,'passes',sum(x.split()[5]=='True' for x in rows),'of 9','max pairs',max(float(x.split()[9]) for x in rows))
 a=np.stack([np.loadtxt(folder/f'phase-{s}-{h}-{e}.txt') for s in ('1.25','1.5') for e in ('0','.08','-.08')],axis=1)
 assert a.shape==(2401,6,14) and np.all(a[:,:,0]==np.arange(2401)[:,None]*.5)
 z=a[:,:,1:13:2]+1j*a[:,:,2:13:2]
 p=np.unwrap(np.angle(z.reshape(2401,2,3,3,2)),axis=0)
 base=(p[500,:,0]-p[100,:,0])/200
 y=(p[:,:,1:]-p[:,:,:1])/base[:,None,:,:]
 v=(y[1260:2301]-y[500]).transpose(2,3,0,1,4).reshape(2,3,1041,4)
 return np.stack([v[...,i]-v[...,j] for i,j in combinations(range(4),2)],axis=3)
for h in ('.125','.0625'):
 ref=history(Path('../round1820/one'+h),h)
 delta=history(Path('../round1820/zero'+h),h)-ref
 lower=None
 for a in ('0.9','1.1'):
  folder=Path(a+'_'+h)
  if not (folder/'summary.txt').exists() or not (folder/'summary.txt').stat().st_size:continue
  observed=history(folder,h)-ref
  if a=='0.9':lower=observed
  preds={'endpoint':(1-float(a))*delta}
  if a=='1.1':preds['reverse']=-lower
  for key,pred in preds.items():
   norm=lambda q:np.sqrt(np.sum(q*q,axis=(2,3)))
   rel=norm(observed-pred)/norm(observed)
   print(h,a,key,'errors',rel.ravel(),'maximum',rel.max(),'passed',bool(np.all(rel<.1)))
