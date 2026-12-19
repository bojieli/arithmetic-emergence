from pathlib import Path
import numpy as np
rows={}
for f in sorted(Path('.').glob('h*.dat')):
 h,dt=map(float,f.stem[1:].split('_'))
 z=np.loadtxt(f,ndmin=2)
 assert z.shape[1]==14 and np.isfinite(z).all()
 for r in z:
    rows[h,dt,r[3]]=r
for t in (0,2,4,8,16,32,64):
 for h in [1,.5,.25]:
    if (h,.0625,t) not in rows:continue
    z=rows[h,.0625,t]
    err=z[4:7]
    ref=rows.get((h,.03125,t))
    step=max(abs(err-ref[4:7])) if ref is not None else None
    print('t,h',t,h,'residuals',err,'edge',z[10],'step',step,flush=True)
