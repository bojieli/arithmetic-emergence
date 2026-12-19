from sensitivity import *
from scipy.optimize import linprog
from pathlib import Path
for q in 'lmp':
 for hold in ['stripped','loaded']:
    # Reuse the compact pulse derivative computation
    s=Path('sensitivity.py').read_text()
    exec('if True:\n'+s[s.index('    B,H=kernels'):s.index('    x=beta@a')])
    A=np.column_stack([np.ones(a.shape[1]),a[1:].T/a[1:].std(1)])
    y=a[0]-1
    r=linprog(np.r_[np.zeros(6),1],A_ub=np.column_stack([np.vstack([A,-A]),-np.ones(2*len(y))]),b_ub=np.r_[y,-y],bounds=(None,None),method='highs',options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
    assert r.success
    deviation=A@r.x[:-1]-y
    w=r.ineqlin.marginals[:len(y)]-r.ineqlin.marginals[len(y):]
    print(q,hold,'minimum span per thousand',2000*r.fun,np.ptp(deviation)*1000,'dual abs bound and constraints',abs(2000*w@y),max(abs(w@A)),sum(abs(w)))
