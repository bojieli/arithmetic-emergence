from pathlib import Path
import numpy as np
for path,refdir in [('../../round661/gaussian/gaussian_1e-05_.05.txt','654/formation'),('reverse_1e-05_.05.txt','659/rotation'),('gaussian_1e-05_.025.txt','664/refine')]:
 p=Path(path)
 if not p.exists() or not p.stat().st_size:continue
 a=np.loadtxt(p,ndmin=2);b=np.loadtxt('../../round'+refdir+'/'+p.name)
 n=min(len(a),len(b[::10]))
 assert np.array_equal(a[:n],b[::10][:n]) and np.all(np.diff(a[:,0])==5000)
 t=a[:,0];e=a[:,6];r=np.median(b[60:81,6])
 if len(a)<201:continue
 z=np.convolve(e,np.ones(20)/20,'valid')
 print(p,n,'matched',t[-1], 'reference',r*4*np.pi,'last fraction',z[-1]/r,'last vs 1M',z[-1]/z[181])
 for ref in (r,np.median(e[6:9]),z[181]):
  f=(z<.9*ref)&(t[19:]>1e5)
  print('ref',ref*4*np.pi,'first end',next(iter(t[19:][f]),None),'sustained start',next(iter(t[19:][np.flatnonzero(np.convolve(f,np.ones(100),'valid')==100)]),None))
 for T in (10,20,25,30,35,40):
  if t[-1]>=T*1e6:print(T,a[(t>T*1e6-1e5)&(t<=T*1e6),5:8].mean(0)*4*np.pi)
