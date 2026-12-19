import numpy as np
from flight import measure
for c in [.487339717,.61,.75]:
 t=np.arange(9601)*.5
 x=(np.array([512,1024,1536])-192-t[:,None]*c)/96
 y=.02*np.maximum(0,1-x*x)**6
 r=measure(np.repeat(y[:,:,None],125,axis=2))
 assert r['valid'] and all(abs(v/c-1)<.001 for key in ['speed','half','fixed'] for v in r[key])
 assert not measure(np.zeros_like(y[:,:,None]))['valid']
 print(c,r['speed'][0])
