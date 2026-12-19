import numpy as np
f=np.load('weak.npz')
q=np.stack([f['dX'],f['dP']])
assert q.shape==(2,4002,5,5,5)
q=q-q.mean(axis=3,keepdims=True)
q*=1.e-5/np.max(np.hypot(q[0],q[1]/.414))
q.astype('d').tofile('proj414.bin')
s=open('odd.cpp').read().replace('pert.bin','proj414.bin')
open('weak.cpp','w').write(s)
