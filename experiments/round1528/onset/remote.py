import numpy as np,hashlib,json
from pathlib import Path
from measure import mass
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(60001,5,389))
 x=json.loads(Path(name).read_text())
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 z=q-1j*v/mass
 ph=np.unwrap(np.angle(z),axis=0)
 ph-=ph[:1].copy()
 rates=ph[9600,0]/4800
 y=(ph-ph[:,0:1])/rates
 odd=(y[:,1::2]-y[:,2::2])/2
 delta=odd[:,1]-odd[:,0]
 import base64
 for key,v in [('early',delta[:30001]),('late',delta[30000:])]:
  assert abs(abs(v[:,0]-v[:,1]).max()-x['metrics'][key+'Max'])<1e-9
 return hashlib.sha256(a).hexdigest(),base64.b64encode(delta.astype('<f8').tobytes()).decode()
print(json.dumps({n:run(n) for n in names},allow_nan=False))
