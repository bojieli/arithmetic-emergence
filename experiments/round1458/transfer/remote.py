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
 import base64
 y=shifts[:,:,0]-shifts[:,:,1]
 rows=json.loads(Path(name).read_text())['rows']
 checks=[]
 for i,e in [(3,.006),(4,-.006)]:
  r,=[r for r in rows if r['eps']==e and r['noise']==1e-6 and r['stop']==30000]
  pred=np.sign(e)*(y[:,2]-y[:,1])+2*(y[:,2]+y[:,1])
  checks.extend([abs(abs(y[:,i]).max()-r['extra']),abs(abs(pred-y[:,i]).max()-r['prediction_error'])])
 assert max(checks)<1e-9
 buf=np.ascontiguousarray(shifts[:,1:,:],dtype='<f8')
 return hashlib.sha256(a).hexdigest(),dict(h=h,d=d,s=s,error=max(checks),data=base64.b64encode(buf).decode())
print(json.dumps({n:run(n) for n in names},allow_nan=False))
