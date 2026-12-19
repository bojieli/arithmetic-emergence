import numpy as np,json,hashlib
from pathlib import Path
from measure import mass
def shifts(a):
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 phase=np.unwrap(np.angle(q-1j*v/mass),axis=0)
 phase-=phase[:1].copy()
 t=(phase-phase[:,0:1])/(phase[9600,0]/4800)
 return t[:,:,0]-t[:,:,1]
import base64
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(60001,5,389))
 r=json.loads(Path(name).read_text())['rows']
 y=shifts(a)
 odd=(y[:,1::2]-y[:,2::2])*.5
 for j in range(5):
  x=r[8*j+3]
  assert x['stop']==30000 and x['initial']==a[0,j,0] and x['charge0']==a[0,j,4]
  assert abs(x['extra']-max(abs(y[:,j])))<1e-9
 for j,k in enumerate(['fullOdd','perpOdd']):assert abs(r[3][k]-max(abs(odd[:,j])))<1e-9
 delta=(a[0,1::2]-a[0,2::2])/2
 return hashlib.sha256(a).hexdigest(),dict(E=delta[:,0].tolist(),Q=delta[:,4].tolist(),history=base64.b64encode(np.ascontiguousarray(odd[30000:],dtype='<f8')).decode())
print(json.dumps({n:run(n) for n in names},allow_nan=False))
