import numpy as np,json,sys,hashlib
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
a=np.frombuffer(raw,dtype='<f8').reshape(9601,5,29)
assert np.isfinite(a).all() and (a[:,:,4]>0).all()
rows=[]
for k,detector in enumerate(['site','uniform','smooth']):
 y=a[:,:,5+8*k:13+8*k]
 z=y[:,:,0:4:2]+1j*y[:,:,1:4:2]-1j*(y[:,:,4:8:2]+1j*y[:,:,5:8:2])/[.4156269377774534,.3594356706798569]
 p=np.unwrap(np.angle(z),axis=0);p-=p[:1].copy()
 shifts=(p-p[:,0:1])/(p[-1,0]/4800)
 dr=(p[4800:]-p[2400:-2400])/p[2400,0]-1
 for i,eps in enumerate([0,.001,.003,.006,.01]):
  r=a[:,i];step=np.diff(p[:,i],axis=0)
  x=dict(detector=detector,eps=eps,retention=r[:,2].min()/r[0,1],charge=abs(r[:,4]/r[0,4]-1).max(),energy=abs(r[-1,0]/r[0,0]-1),pair=abs(dr[:,i,0]-dr[:,i,1]).max(),individual=abs(dr[:,i]).max(),extra=abs(shifts[:,i,0]-shifts[:,i,1]).max(),readable=bool(step.min()>0 and step.max()<np.pi and abs(z[:,i]/z[0,i]).min()>.05))
  x['timing']=bool(x['readable'] and max(x['pair'],x['individual'])<=.0005 and x['extra']<.05)
  x['physical']=bool(x['timing'] and x['charge']<.001 and x['retention']>=.5)
  rows.append(x)
print(json.dumps(dict(rows=rows,sha256=hashlib.sha256(raw).hexdigest()),allow_nan=False))
