from pathlib import Path
import json,hashlib
from measure import *
def bounds(d,start):
 r=d[:,0]/d[:,1]
 single=np.ptp(d,axis=0)/(d.max(0)+d.min(0))
 return dict(bound=1e6*(1-np.sqrt(r.min()/r.max())),single=1e6*single.max(),low=start+.5*(int(r.argmin())%n),high=start+.5*(int(r.argmax())%n))
def sample(name):
 global n
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 rows=json.loads(Path(name).read_text())['rows'][::2]
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]-1j*(a[:,:,9:13:2]+1j*a[:,:,10:13:2])/mass
 p=np.unwrap(np.angle(z),axis=0)
 d=p[4800:]-p[2400:-2400]
 assert d.min()>0
 e=d/(p[2400]-p[0])-1
 out=[]
 for i,x in enumerate(rows):
  steps=np.diff(p[:,i],axis=0)
  assert x['core'] and (abs(z[:,i]/z[0,i])>.05).all() and steps.min()>0 and steps.max()<np.pi
  worst=max(abs(e[:,i]).max(),abs(np.diff(e[:,i],axis=1)).max())
  assert abs(worst-max(x[k] for k in ('ordinary','central','firstpair')))<1e-10
  assert x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5
 for start in (1200,2600):
  v=d[2*(start-1200):]
  n=len(v)
  for i in range(6):
   b=v[:,i] if i<5 else v.transpose(1,0,2).reshape(-1,2)
   out.append(dict(seed=x['seed'],h=x['h'],dt=x['dt'],pulse=rows[i]['pulse'] if i<5 else 'pooled',start=start,**bounds(b,start)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
