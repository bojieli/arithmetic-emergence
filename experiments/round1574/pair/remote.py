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
 M=(z[:,1::2]+z[:,2::2])/2
 D=(z[:,1::2]-z[:,2::2])/2
 Z=z[:,:1]
 den=float((abs(M)/abs(Z)).min())
 assert den>0
 u=D/M
 def project(y):
  d=(y-y[:1])/rate
  c=d[:,:,0]-d[:,:,1]
  return (c[:,1]-c[:,0])[30000:]
 full=project((p[:,1::2]-p[:,2::2])/2)
 approx=[project(x.imag) for x in (D/Z,u*abs(M/Z),D/Z*abs(Z/M),u,u+u**3/3)]
 return hashlib.sha256(a).hexdigest(),float(abs(u).max()),den,np.stack([full,*approx])
def rms(x):return float(np.sqrt(np.mean(x*x)))
def run(tag):
 paths=[Path('../ae1466')/(tag+'.raw'),Path(tag+'_0.003.raw'),Path(tag+'_0.0015.raw')]
 digests,peaks,mins,(A,B,C)=zip(*(read(p) for p in paths))
 L=A-2*B;K=8*(B-2*C)
 f=L[0]
 out=dict(peaks=peaks,mins=mins,digests=digests,linear=rms(f),cubic=rms(f-K[0]))
 for label,x,k in zip(['total','original','phase','amplitude','pair','series'],L,K):
  out[label]=[rms(x-f),rms(k-K[0]),rms(f-k)/rms(f)]
 return out
print(json.dumps({s:run(s) for s in names},allow_nan=False))
