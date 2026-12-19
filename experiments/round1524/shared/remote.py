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
 y=y[:,:,0]-y[:,:,1]
 odd=(y[:,1::2]-y[:,2::2])/2
 assert abs(abs(odd[:,0]).max()-x['rows'][3]['fullOdd'])<1e-9
 full=odd[30000:,0]
 delta=odd[30000:,1]-full
 import base64
 assert abs(abs(delta).max()-x['metrics']['lateMax'])<1e-9
 return hashlib.sha256(a).hexdigest(),base64.b64encode(delta.astype('<f8').tobytes()).decode()
print(json.dumps({n:run(n) for n in names},allow_nan=False))
