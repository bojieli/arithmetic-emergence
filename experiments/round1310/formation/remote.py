from pathlib import Path
import numpy as np,json,hashlib
def analyze(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384::2]+1j*a[:,:,385::2]
 z=q-1j*v/[.4156269377774534,.3594356706798569]
 p=np.unwrap(np.angle(z),axis=0)
 rates=(p[2400:]-p[:-2400])/1200
 rows=[]
 for i in range(5):
  r=a[:,i,2]/a[0,i,1]
  c=a[:,i,3]/a[0,i,3]
  x=dict(launch=float(r[0]),r1200=float(r[2400]),r2400=float(r[4800]),end=float(r[-1]),minimum=float(r.min()),tmin=float(r.argmin()/2),late_min=float(r[4800:].min()),core_end=float(c[-1]),core_min=float(c.min()),core1200=float(c[2400]))
  for key,cal,start in [('original',0,2400),('early',0,4800),('late',2400,4800)]:
   e=rates[start:,i]/rates[cal,0]-1
   x[key+'_pair']=float(abs(e[:,0]-e[:,1]).max())
   x[key+'_worst']=max(float(abs(e).max()),x[key+'_pair'])
  rows.append(x)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({f:analyze(f) for f in names},allow_nan=False))
