import numpy as np
d=np.loadtxt('fastpilot.txt');p=np.loadtxt('pilot.txt')
assert d.shape==p.shape
print('maximum differences',np.max(abs(d-p),axis=0))
assert np.allclose(d,p,rtol=1e-7,atol=1e-8)
