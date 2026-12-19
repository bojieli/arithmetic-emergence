import numpy as np
import sys
sys.path.insert(0,'../../round669/rotation')
from laws import *
rng=np.random.default_rng(692)
for name,law in [('b',base),('s',swap)]:
    b=block(name,1)[0].sum().real
    a=block(name,2)[0].sum().real
    u,v,t=rng.normal(size=5),*rng.normal(size=2)
    field=np.tile([u,u,[v]*5,[t]*5,[v]*5],(5,1,1)).ravel()
    mean=u.mean()
    g=.4*(a*np.cos(4*np.pi*np.arange(5)/5)+b*np.cos(2*np.pi*np.arange(5)/5))
    q=np.array([np.roll(g,k)@u+(mean-v)/8 for k in range(5)])
    recover=np.tile([q,q,[(2*v-t-mean)/8]*5,[(t-v)/4]*5,[(2*v-t-mean)/8]*5],(5,1,1)).ravel()
    print(name,'error',np.max(abs(law@field-recover)), 'mass2',a,b)
    assert abs(law@field-recover).max()<1.e-12
