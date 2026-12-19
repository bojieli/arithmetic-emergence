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
 p,m=shifts[:,3],shifts[:,4]
 for mode,x in [('plus',p),('minus',m),('odd',(p-m)/2),('even',(p+m)/2)]:
  s=np.vstack((np.zeros(2),np.cumsum((x[:-1]+x[1:])/2,axis=0)))
  for w in (60,600,1200):
   n=2*w
   avg=(s[n:]-s[:-n])/n
   for start in (0,15000):
    raw=max(abs(x[2*start:,0]-x[2*start:,1]))
    j=int(np.argmax(abs(avg[2*start:,0]-avg[2*start:,1])))+2*start
    a0,a1=avg[j]
    peak=abs(a0-a1)
    direct=(x[j+1:j+n].sum(axis=0)+(x[j]+x[j+n])/2)/n
    assert max(abs(avg[j]-direct))<1e-10 and peak<=raw+1e-10
    rows.append(dict(h=r['h'],dt=r['dt'],beta=int(Path(name).stem.split('_')[4])/100,mode=mode,start=start,w=w,raw=raw,peak=peak,ratio=peak/raw,end=j/2+w,a0=a0,a1=a1))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
