import numpy as np
from pathlib import Path
m=.4156269377774534
print('ω U0 A1_over_delta xU_tail (U0 ref 1.93832284, xU ref 3.5053297)')
for f in sorted(Path('.').glob('core_*.npz')):
 a=np.load(f);w=float(a['w']);Y=a['A'][:,0].mean(1)
 d=m-w
 print(f.name,*(round(float(q),8) for q in [(1-Y[0])*m/d,a['A'][0,1,0]/d,(1-Y[-1])*a['r'][-1]*m*np.sqrt(2*m/d)]))
