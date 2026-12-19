from pathlib import Path
import hashlib,json,numpy as np
from measure import mass
def spec(x):
 t=np.arange(len(x))*.5
 t-=t.mean()
 y=x-x.mean()-t*(x@t)/(t@t)
 f=np.fft.rfftfreq(len(t),.5)*2*np.pi
 a=abs(np.fft.rfft(np.hanning(len(t))*y))
 m=(f>=.0015)&(f<=.04)
 return f[m][a[m].argmax()],(a[m]/np.linalg.norm(a[m])).tolist()
def run(name):
 s,h,d,_,_,seed=map(float,Path(name).stem.split('_'))
 a=np.memmap(Path(name).with_suffix('.raw'),mode='r',dtype='<f8',shape=(60001,5,389))
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 z=q-1j*v/mass
 phase=np.unwrap(np.angle(z),axis=0)
 phase-=phase[:1].copy()
 odd=(phase[:,3]-phase[:,4])/(2*phase[9600,0]/4800)
 reference=json.loads(Path(name).read_text())['spectrum']
 out=dict(s=s,h=h,d=d)
 for tag,x in [('peak',odd[:,0]-odd[:,1]),('envelope',np.log(abs(z[:,0,0])))]:
  assert abs(spec(x[30000:60000])[0]-reference[tag])<1e-12
  for label,k in [('fixed',1),('scaled',(s/1.25)**2)]:
   ix=k*np.arange(7200,23200)
   assert ix[-1]<len(x)-1
   out[tag+label]=spec(np.interp(ix,np.arange(len(x)),x))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:run(n) for n in names},allow_nan=False))
