import numpy as np
from pathlib import Path
count=0
for tag,prefix in [('results',''),('edge1','edge1_'),('edge2','edge2_'),('fixed','fixed_')]:
    rows=Path(tag+'.txt').read_text().splitlines()[1:]
    for row in rows:
        d,k,q,h,dt,A,amin,jac,field,phase,*_=map(float,row.split())
        with np.load(f'{prefix}d{int(d)}_k{int(k)}_q{q:.4f}.npz') as f:
            t,x,y,a,w,p,r,u=f[f'{h}_{dt}'].T
            assert (31.5<t[-1]<=32) and np.allclose(np.hypot(x,y),a)
            n=lambda z:np.linalg.norm(z[t>=4])
            assert abs(n(w-p)/n(p)-phase)<1e-8
            assert abs(n(r)/n(u)-field)<1e-8
            if h==.4 and dt==.02:assert n(f['fd1e-06']-w)/n(p)<2e-7
        count+=1
assert count==264
print(count,'traces confirmed')
