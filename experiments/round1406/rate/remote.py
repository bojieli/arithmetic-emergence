import numpy as np,json,hashlib
from pathlib import Path
from measure import mass
def run(name):
 records=json.loads(Path(name).read_text())['rows']
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(60001,5,389))
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 z=q-1j*v/mass
 phase=np.unwrap(np.angle(z),axis=0)
 phase-=phase[:1].copy()
 shifts=(phase-phase[:,0:1])/(phase[9600,0]/4800)
 y=shifts[:,:,0]-shifts[:,:,1]
 plus,minus=y[:,3],y[:,4]
 odd,even=(plus-minus)/2,(plus+minus)/2
 checks=[]
 for r in records:
  if abs(r['eps'])!=.006 or r['noise']!=1e-6 or r['stop']<15000:continue
  n=r['stop']*2+1
  x=plus if r['eps']>0 else minus
  checks.extend(abs(r[k]-v) for k,v in [('extra',max(abs(x[:n]))),('end_shift',x[n-1]),('odd',max(abs(odd[:n]))),('even',max(abs(even[:n])))])
 assert len(checks)==16 and max(checks)<1e-9
 rows=[]
 t=np.arange(60001)*.5-11250
 train=slice(15000,30001)
 for mode,x in [('plus',plus),('minus',minus),('odd',odd),('even',even)]:
  c=x[train].mean()
  slope=t[train]@x[train]/(t[train]@t[train])
  u=x[30001:]
  line=c+slope*t[30001:]
  def rms(v):return np.sqrt(np.mean(v*v))
  rows.append(dict(h=r['h'],dt=r['dt'],beta=int(Path(name).stem.split('_')[4])/100,mode=mode,check=max(checks),slope=slope,constant=rms(u-c),linear=rms(u-line),peak=max(abs(u-line)),forecast=int(max(max(abs(x[:30001])),max(abs(line)))>=.05),actual=int(max(abs(x))>=.05)))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
