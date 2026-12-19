from pathlib import Path
import json,hashlib
from measure import *
def bounds(d,start):
 r=d[:,0]/d[:,1]
 single=np.ptp(d,axis=0)/(d.max(0)+d.min(0))
 return dict(bound=1e6*(1-np.sqrt(r.min()/r.max())),single=1e6*single.max(),low=start+.5*(int(r.argmin())%n),high=start+.5*(int(r.argmax())%n))
def sample(name):
 global n
 a_raw=a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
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
 for length in sorted({32,*range(20,1201,20)}):
  m=2*length
  v=p[2400+m:]-p[2400:-m]
  r=v[:,:,0]/v[:,:,1]
  b=1e6*(1-np.sqrt(r.min(0)/r.max(0)))
  for i,row in enumerate(rows):
   ratio=r[:,i]/r[:,0]
   a=1e6*(1-np.sqrt(np.minimum(ratio,1/ratio)))
   out.append(dict(seed=x['seed'],h=x['h'],dt=x['dt'],width=x.get('width',384),pulse=row['pulse'],length=length,bound=b[i],control=b[0],paired=a.max(),when=1200+.5*int(a.argmax())))
 return hashlib.sha256(a_raw).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
