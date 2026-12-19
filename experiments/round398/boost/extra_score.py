import numpy as np
from pathlib import Path
for f in sorted(Path('.').glob('h*_s*_b*.dat')):
 z=np.loadtxt(f)
 assert z.shape==(7,10) and (z[:,0]==[0,2,4,8,16,32,64]).all() and np.isfinite(z).all()
 print(f.stem,'peak',np.abs(z[:,1:4]).max(0),'edge',max(z[:,6]))
