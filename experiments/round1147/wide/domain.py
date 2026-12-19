import numpy as np,sys
sys.path.insert(0,'../../round1136/convergence')
from orders import obs,stats,calc
s='../../round1138/spatial/compact/rest'
r='compact/rest'
def nominal(p):return np.load(p+'-modes.npz')['nominal']
print('maximum detector absolute difference per channel',abs(nominal(s)-nominal(r)).max(axis=0))
a=calc(s,70.);b=calc(r,70.)
print('maximum phase discrepancy',abs(a-b).max())
z=calc('compact/wide',70.)
stats(obs(a,z,.5),obs(b,z,.5),.5)
