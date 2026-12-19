import numpy as np,base64,json,hashlib
from pathlib import Path
from measure import mass
def run(name):
 p=Path(name).with_suffix('.raw')
 a=np.memmap(p,dtype='<f8',mode='r').reshape(-1,5,388)
 digest=hashlib.sha256(a).hexdigest()
 a=a[:58801]
 assert len(a)==58801
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]-1j*(a[:,:,9:13:2]+1j*a[:,:,10:13:2])/mass
 p=np.unwrap(np.angle(z),axis=0)
 v=(p[2400:]-p[2400])/((p[2400]-p[0])/1200)
 x=v[::2,[0,3]] if training else v[:,2:]
 return digest,base64.b64encode(np.ascontiguousarray(x,dtype='<f8')).decode()
print(json.dumps({n:run(n) for n in names}))
