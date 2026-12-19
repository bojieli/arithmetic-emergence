import numpy as np,json,hashlib
from pathlib import Path
def first(c):
 ix=np.flatnonzero(abs(c)>=.001)
 return int(ix[0])*.5 if len(ix) else None
def run(name):
 T=15000 if Path.cwd().name=='ae1357' else 30000
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(2*T+1,5,389))
 records=json.loads(Path(name).read_text())['rows']
 rows=[]
 for i,e in [(0,0),(3,.006)]:
  old,=[r for r in records if r['stop']==T and r['noise']==1e-6 and r['eps']==e]
  c=a[:,i,4]/a[0,i,4]-1
  assert abs(abs(c).max()-old['drift'])<1e-9
  def longest(x):
   p=np.flatnonzero(np.diff(np.r_[False,x>=.001,False].astype(int)))
   return float(max([0]+list(p[1::2]-p[::2]-1))*.5)
  def mean(x):return (x.sum()-(x[0]+x[-1])/2)/(len(x)-1)
  tail=c[-2401:]
  r=dict(T=T,h=old['h'],dt=old['dt'],beta=1 if T==15000 else int(Path(name).stem.split('_')[4])/100,seed=old['seed'],eps=e,raw=first(c),peak=float(abs(c).max()),longest=max(longest(c),longest(-c)),signed=float(mean(tail)),absolute=float(mean(abs(tail))),fraction=float(np.mean(abs(tail)>=.001)))
  s=np.r_[0,np.cumsum(.5*(c[1:]+c[:-1]))]
  for w in (120,600):
   n=2*w
   m=(s[n:]-s[:-n])/n
   assert abs(m[-1]-mean(c[-n-1:]))<1e-10
   t=first(m)
   r['cross'+str(w)]=None if t==None else t+w
   r['peak'+str(w)]=float(abs(m).max())
  rows.append(r)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
