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
 shifts=(phase-phase[:,0:1])/(phase[9600,0]/4800)
 y=shifts[:,3:5,:]
 diff=y[:,:,0]-y[:,:,1]
 rows=json.loads(Path(name).read_text())['rows']
 errors=[]
 def peak(v):return float(abs(v).max())
 for t in (4800,7500,15000,30000):
  x=diff[:2*t+1]
  for j,e in enumerate((.006,-.006)):
   r,=[r for r in rows if r['eps']==e and r['noise']==1e-6 and r['stop']==t]
   errors.extend([abs(r['extra']-peak(x[:,j])),abs(r['odd']-peak((x[:,0]-x[:,1])/2)),abs(r['even']-peak(x.mean(axis=1))),abs(r['end_shift']-x[-1,j])])
 assert max(errors)<1e-9
 out=[]
 for label,end in [('full',30000),('physical',20000),('scaled',20000*(s/1.25)**2)]:
  if end>30000:continue
  n=int(np.floor(2*end+1e-8))+1
  x=y[:n];D=diff[:n];M=x.mean(axis=2)
  rms=lambda z:float(np.sqrt(np.mean(z*z)))
  I=rms(x)
  assert abs(I**2-rms(M)**2-rms(D)**2/4)<1e-12
  out.append(dict(h=h,dt=d,s=s,window=label,end=(n-1)/2,I=I,C=rms(D)/(2*I),D=rms(D),M=rms(M),individual=peak(x),common=peak(M),extra=peak(D),check=max(errors)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:run(n) for n in names},allow_nan=False))
