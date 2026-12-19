import numpy as np
from pathlib import Path
for p in sorted(Path('.').glob('*dat')):
 if p.stat().st_size!=1944000:continue
 a=np.fromfile(p).reshape(81,1000,3)
 assert np.isfinite(a).all()
 print(p,a.shape,a[0].min(0),a[-1].max(0),np.max(abs(a[:,0])))
