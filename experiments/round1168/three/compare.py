from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,'../../round1114/transfer')
import receiver as a
def pair(folder,rest='rest'):
    return np.stack([a.wave(Path(folder)/'compact'/name)['phase'] for name in [rest,'axial']])
def score(k,x):
    p,q=x
    u=a.inverse(p,q)
    print(k,'matched',1e6*(a.fit(q)/a.fit(np.interp(a.tau,a.t,p))-1),'whole',1e6*((u[-1]-u[2000])/(6000*a.s)-1))
    print('windows',a.windows(u)[:4],a.windows(u,3000)[:4])
    return u
def diff(k,u,v):
    print(k,'max interval error',a.windows(a.tau+(u-v))[:4])
C=pair('../../round1123/timestep')
T=pair('../../round1135/confirm','static')
I=pair('../../round1159/space')
prior=score('R1159',I)
coarse=score('R1135',T)
proj=score('additive',I+(T-C))
fine=Path('../../round1155/joint/compact/axial.npz').exists()
if fine:
    F=pair('../../round1155/joint')
    fa=score('R1155',F)
    w=((2/3)**4-.5**4)/(1-.5**4)
    interp=score('fourth',F+w*(T-F))
if '--verify' in sys.argv:
    r=Path('../light/compact/rest')
    z=Path('compact/axial')
    a.comparison(r,z)
    obs=score('measured',np.stack([a.wave(j)['phase'] for j in [r,z]]))
    for k,x in [('prior',prior),('coarse',coarse),('additive',proj)]:diff(k,x,obs)
    if fine:
        diff('fine',fa,obs)
        diff('fourth',interp,obs)
