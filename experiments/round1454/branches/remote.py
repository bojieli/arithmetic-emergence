from pathlib import Path
import hashlib,json,numpy as np
from measure import mass
def run(name):
 s,h,d,_,_,seed=map(float,Path(name).stem.split('_'))
 a=np.memmap(Path(name).with_suffix('.raw'),mode='r',dtype='<f8',shape=(60001,5,389))
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 z=q-1j*v/mass
 phase=np.unwrap(np.angle(z),axis=0)
 phase-=phase[:1].copy()
 shifts=(phase-phase[:,0:1])/(phase[9600,0]/4800)
 u=(shifts[30000:60000,3]-shifts[30000:60000,4])/2
 t=np.arange(len(u))*.5
 t-=t.mean()
 w=np.hanning(len(t))
 F=2*np.fft.rfft((u-u.mean(axis=0)-t[:,None]*(t@u)/(t@t))*w[:,None],axis=0)/w.sum()
 freq=2*np.pi*np.fft.rfftfreq(len(t),.5)
 def peak(x):return np.argmax(abs(x)*((freq>=.0015)&(freq<=.04)))
 j=peak(F[:,0]-F[:,1])
 check=json.loads(Path(name).read_text())['spectrum']
 ratio=F[j,0]/F[j,1]
 assert abs(freq[j]-check['peak'])<1e-12 and abs(ratio-complex(check['real'],check['imag']))<1e-8*max(1,abs(ratio))
 out=dict(s=s,h=h,dt=d,difference=freq[j],dominant=['ordinary','central'][int(abs(ratio)<1)],cancel=abs(F[j,0]-F[j,1])/sum(abs(F[j])))
 for i,k in enumerate(['ordinary','central']):
  ix=peak(F[:,i])
  out[k]=freq[ix]
  out[k+'Peak']=abs(F[ix,i])
  out[k+'AtDiff']=abs(F[j,i])
  out[k+'Fraction']=abs(F[j,i]/F[ix,i])
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:run(n) for n in names},allow_nan=False))
