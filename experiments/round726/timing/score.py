import numpy as np
from scipy.optimize import minimize_scalar
from pathlib import Path
c=.712768189823743;m=np.loadtxt('mass.txt')
k=np.pi/5
def freq(y):
 t=.2*np.arange(len(y));z=y*np.hanning(len(y))
 a=abs(np.fft.rfft(z,32768));dw=10*np.pi/32768
 peak=np.argmax(a)
 return minimize_scalar(lambda w:-abs(z@np.exp(-1j*w*t)),bounds=((peak-1)*dw,(peak+1)*dw),method='bounded',options={'xatol':1e-12}).x
def score(w):
 v=(w[:,3]-w[:,1])/k
 slope=(w[:,2]-k*v)/w[:,0]
 target=np.sqrt(np.maximum(0,1-v*v/c**2))
 return v,slope,target,slope-target
ideal=np.hypot(m[:,None],c*k*np.arange(4)/2)
bias=score(ideal)[-1]
print('ideal',score(ideal))
for j in range(3):
 for h in ['.008','.004','.002','.001']:
  p=Path(f'{j}_{h}.txt')
  if not p.is_file() or not p.stat().st_size:continue
  a=np.loadtxt(p)
  assert np.allclose(a[:,0],np.arange(801)*.2) and np.isfinite(a).all()
  w=np.array([freq(z) for z in a[:,1:].T]).reshape(3,4)
  v,s,t,d=score(w)
  print(j,h,'corrected',d-bias,'disp error',abs(w-ideal).max(),'pass',np.all(abs(d-bias)<.002) and np.all(abs(v)<c))
  if h=='.001':print('v, observed, target',v,s,t,'frequencies',w)
