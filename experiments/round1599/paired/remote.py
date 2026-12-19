from pathlib import Path
import json,hashlib
from measure import *
import re
def vec(k):
 a=np.fromstring(re.search(k+r'\[\d+\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',')
 return np.tile(a,5) if len(a)==25 else a.astype(int)
proj=np.stack([vec('r0')+1j*vec('i0'),vec('r1')+1j*vec('i1')],axis=1)/125
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 rows=json.loads(Path(name).read_text())['rows'][::2]
 x=rows[0]
 assert [r['pulse'] for r in rows]==[0,.002,-.002,.02,-.02]
 u=a[:,[0,3,4]]
 z=u[:,:,5:9:2]+1j*u[:,:,6:9:2]-1j*(u[:,:,9:13:2]+1j*u[:,:,10:13:2])/mass
 q=(u[:,:,138:263]-1)@proj
 out=[]
 for site,w in [('core',z[8:-8]),('sensor',q[8:-8]-1j*velocity(q)/mass)]:
  p=np.unwrap(np.angle(w),axis=0)
  assert np.diff(p,axis=0).min()>0 and np.diff(p,axis=0).max()<np.pi and abs(w/w[0]).min()>.05
  for length in (32,120,920,1200):
   for start in (1204,2600):
    i=2*start-8;m=2*length
    d=p[i+m:]-p[i:-m]
    r=d[:,:,0]/d[:,:,1]
    for arm,j,k in [('plus',1,0),('minus',2,0),('both',1,2)]:
     log=np.log(r[:,j]/r[:,k])
     v=-1e6*np.expm1(-abs(log)/2)
     out.append(dict(seed=x['seed'],h=x['h'],dt=x['dt'],width=x.get('width',384),arm=arm,length=length,site=site,start=start,paired=v.max(),when=start+.5*int(v.argmax()),low=log.min(),high=log.max()))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
