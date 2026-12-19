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
 even=(y[:,1::2]+y[:,2::2])/2
 ref=r[0]['seed']==158
 checks=[]
 for j in range(5):
  arm=r[8*j+3]
  assert arm['initial']==a[0,j,0] and arm['stop']==30000
 for row in r[:4]:
  for i,key in enumerate(['parEven' if ref else 'fullEven','perpEven']):
   checks.append(abs(row[key]-abs(even[:2*row['stop']+1,i]).max()))
 assert max(checks)<1e-9
 energy=a[0,1::2,0]/2+a[0,2::2,0]/2-a[0,0,0]
 return hashlib.sha256(a).hexdigest(),dict(control=hashlib.sha256(np.ascontiguousarray(a[:,0])).hexdigest(),energy=energy.tolist(),check=max(checks),history=base64.b64encode(np.ascontiguousarray(even,dtype='<f8')).decode())
print(json.dumps({n:run(n) for n in names},allow_nan=False))
