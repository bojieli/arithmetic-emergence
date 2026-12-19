import numpy as np,glob
from scipy.signal import find_peaks
for f in sorted(glob.glob('../../round634/weak/weak*txt')):
 data=np.loadtxt(f)
 t=data[:,0]
 print(f)
 for j in [3,5,6,7]:
  E=data[:,j]
  y=E/E.mean()-1
  p=abs(np.fft.rfft(y*np.hanning(len(y))))*4/len(y)
  ix=find_peaks(p)[0]
  ix=ix[np.argsort(-p[ix])][:5]
  print(j,' '.join('%.7g/%.5g'%(i*2*np.pi/t[-1],p[i]) for i in ix))
