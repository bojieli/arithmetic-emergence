import numpy as np
from pathlib import Path
for f in sorted(Path('.').glob('weak*_spectrum.npz')):
 dt=float(f.stem.split('_')[3]);seed=float(f.stem.split('_')[1])
 a=np.load(f)['spectrum'];t=(np.arange(len(a))+.5)*1e6
 print(f,len(a),'γ prediction fit, log R2, predicted launch and bin-based fit, overlap')
 for key in ['0_0.02131','0_0.02182','1_0.02182']:
  if not seed and key.startswith('1'):continue
  m=np.load(f'fast360_weak_1_{dt}_{key}.npz')
  v=m['x'][6].conj()
  center=2*m['w']-m['z'].imag-3*np.pi/10
  lines=a[:,2+int(key[0])]
  idx=np.argmin(abs(lines[:,:,0].real-center),axis=1)
  line=lines[np.arange(len(a)),idx]
  proj=abs(line[:,2:]@v.conj())
  slope,intercept=np.polyfit(t,np.log(proj),1)
  r2=1-np.var(np.log(proj)-slope*t)/np.var(np.log(proj))
  print(key,'%.6g %.6g %.6g %.6g %.6g %.6g'%(m['z'].real,slope,r2,abs(m['coeff'][2 if seed else 0]),np.exp(intercept),np.median(proj/line[:,1].real)))
