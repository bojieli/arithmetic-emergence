import sys,json,base64,hashlib,zlib
import numpy as np
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
x=np.frombuffer(raw,dtype='<f8').reshape(9601,5,13)
assert np.isfinite(x).all() and np.all(x[:,:,4]>0)
z=x[:,:,5:9:2]+1j*x[:,:,6:9:2]-1j*(x[:,:,9:13:2]+1j*x[:,:,10:13:2])/[.4156269377774534,.3594356706798569]
p=np.unwrap(np.angle(z),axis=0)
dr=(p[4800:]-p[2400:-2400])/(p[2400]-p[0])-1
rows=[]
for i in range(5):
 a=x[:,i];d=np.diff(p[:,i],axis=0)
 r=dict(energy=abs(a[-1,0]/a[0,0]-1),retention=a[:,2].min()/a[0,1],charge=abs(a[:,4]/a[0,4]-1).max(),individual=abs(dr[:,i]).max()*1e6,pair=abs(dr[:,i,0]-dr[:,i,1]).max()*1e6,readable=bool(d.min()>0 and d.max()<np.pi and abs(z[:,i]/z[0,i]).min()>.05))
 rows.append(r)
print(json.dumps(dict(sha256=hashlib.sha256(raw).hexdigest(),rows=rows,trace=base64.b64encode(zlib.compress(x[:,:,4].copy().tobytes())).decode()),allow_nan=False))
