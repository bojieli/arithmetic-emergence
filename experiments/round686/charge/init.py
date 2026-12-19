from pathlib import Path
import numpy as np
for name,pat in [('sel','../../round654/*/gaussian_1e-05.bin'),('rnd','../../round665/*/random66514_1e-05.bin')]:
 with open(next(Path('../..').glob(pat[6:])),'rb') as f:
    idx=np.fromfile(f,'i',625).reshape(125,5)
    w=np.fromfile(f,'d',5);assert np.all(w==[.5,-.125,-.125,-.125,-.125])
    data=np.fromfile(f,'d').reshape(2,125,801)
 r=np.arange(1,801)
 A=np.stack([r*np.exp(-r*r/(2*70**2)),r*np.exp(-r*r/288)])
 c=np.linalg.lstsq(A.T,data[:,:,1:].reshape(-1,800).T,rcond=None)[0].reshape(2,2,125)
 err=np.max(abs((c.reshape(2,-1).T@A).reshape(2,125,-1)-data[:,:,1:]));print(name,err)
 assert err<1e-13
 with open(name+'.bin','wb') as f:
    idx.tofile(f);c.tofile(f)
