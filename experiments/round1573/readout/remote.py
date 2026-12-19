from pathlib import Path
from measure import mass
import numpy as np,hashlib,json
def read(path):
 a=np.memmap(path,dtype='<f8',mode='r',shape=(60001,5,389))
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 z=q-1j*v/mass
 p=np.unwrap(np.angle(z),axis=0)
 rate=(p[9600,0]-p[0,0])/4800
 w=z[:,1:]/z[:,:1]-1
 def project(y):
  d=(y-y[:1])/rate
  c=d[:,:,0]-d[:,:,1]
  return ((c[:,2]-c[:,3])-(c[:,0]-c[:,1]))[30000:]/2
 full=project(p[:,1:]-p[:,:1])
 motion=project(w.imag)
 second=project(-.5*(w*w).imag)
 third=project((w**3).imag/3)
 rem=full-motion
 return hashlib.sha256(a).hexdigest(),float(abs(w).max()),np.stack([full,motion,rem,second,third,rem-second-third])
def rms(x):return float(np.sqrt(np.mean(x*x)))
def run(tag):
 paths=[Path('../ae1466')/(tag+'.raw'),Path(tag+'_0.003.raw'),Path(tag+'_0.0015.raw')]
 digests,peaks,(A,B,C)=zip(*(read(p) for p in paths))
 L=A-2*B;K=8*(B-2*C)
 f=L[0]
 assert max(abs(x[0]-x[1]-x[3:].sum(0)).max() for x in (L,K))<1e-12
 out=dict(peaks=peaks,digests=digests,linear=rms(f),weak=rms(K[0])/8,cubic=rms(f-K[0]),strong=rms(A[0]))
 for label,x,k in zip(['total','motion','readout','second','third','rest'],L,K):
  out[label]=[rms(x),float((x@f)/(f@f)),rms(k),rms(f-k)/rms(f)]
 return out
print(json.dumps({s:run(s) for s in names},allow_nan=False))
