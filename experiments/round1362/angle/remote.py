import numpy as np,json,hashlib
from pathlib import Path
from measure import mass
def first(mask):
 a=np.flatnonzero(mask)
 return int(a[0])*.5 if len(a) else None
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,389))
 data=json.loads(Path(name).read_text())['rows']
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]-1j*(a[:,:,384:388:2]+1j*a[:,:,385:388:2])/mass
 p=np.unwrap(np.angle(z),axis=0);p-=p[:1].copy()
 delta=(p-p[:,:1])/(p[9600,0]/4800)
 charge=a[:,:,4]/a[0,:,4]-1
 rows=[]
 for i in range(5):
  r=data[6*i+2]
  assert r['stop']==15000
  c=charge[:,i];ret=a[:,i,2]/a[0,i,1];extra=abs(delta[:,i,0]-delta[:,i,1])
  assert max(abs(abs(c).max()-r['drift']),abs(ret.min()-r['retention']),abs(extra.max()-r['extra']))<1e-9
  x={k:r[k] for k in ['h','dt','seed','eps','drift','retention','extra']}
  x.update(angle=int(name.split("_")[3]),cross=first(abs(c)>=.001),base=first(abs(charge[:,0])>=.001),phase=first(extra>=.05),loss=first(ret<.5),mid=float(c[15000]),end=float(c[-1]),peak_time=int(abs(c).argmax())*.5,departure=float(abs(c-charge[:,0]).max()))
  for j in range(10):x['peak'+str(j+1)]=float(abs(c[j*3000:(j+1)*3000+1]).max())
  x['trace']=c.tolist() if i==0 else []
  rows.append(x)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
