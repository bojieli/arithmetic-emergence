from pathlib import Path
import hashlib,json,numpy as np
from measure import mass
def run(name):
 s,h,d,_,_,seed=map(float,Path(name).stem.split('_'))
 a=np.memmap(Path(name).with_suffix('.raw'),mode='r',dtype='<f8',shape=(60001,5,389))
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 z=q-1j*v/mass
 phase=np.unwrap(np.angle(z),axis=0)
 phase-=phase[:1].copy()
 out=dict(h=h,dt=d,s=s)
 for label,start,end in [('early',7500,15000),('late',15000,30000)]:
  y=phase[2*start:2*end,0,:]
  t=np.arange(len(y))*.5
  t-=t.mean()
  omega=t@y/(t@t)
  for j in range(2):
   out[label+str(j)]=omega[j]
   out[label+'Gap'+str(j)]=mass[j]**2-omega[j]**2
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:run(n) for n in names},allow_nan=False))
