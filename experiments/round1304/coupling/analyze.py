import numpy as np,hashlib,sys,json
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
a=np.frombuffer(raw,dtype='<f8').reshape(9601,5,13)
assert np.isfinite(a).all() and np.all(a[[0,-1],:,0:2]>0)
assert np.ptp(a[0,:,5:],axis=0).max()<1e-14
q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
v=a[:,:,9::2]+1j*a[:,:,10::2]
z=(q-1j*v/[.4156269377774534,.3594356706798569])/2
phase=np.unwrap(np.angle(z),axis=0)
steps=np.diff(phase,axis=0)
rates=(phase[2400]-phase[0])/1200
err=(phase[4800:]-phase[2400:-2400])/(1200*rates)-1
rows=[]
for j in range(5):
 x=err[:,j]
 worst=abs(np.column_stack([x,x[:,0]-x[:,1]])).max(0)
 rows.append(dict(lam=j/4,readable=bool((abs(z[:,j]/z[0,j])>.05).all() and steps[:,j].min()>0 and steps[:,j].max()<np.pi),ordinary=float(worst[0]),central=float(worst[1]),pair=float(worst[2]),retention=float(a[:,j,2].min()/a[0,j,1]),charge=float(abs(a[:,j,4]/a[0,j,4]-1).max()),energy=float(abs(a[-1,j,0]/a[0,j,0]-1))))
print(json.dumps(dict(rows=rows,sha256=hashlib.sha256(raw).hexdigest()),allow_nan=False))
