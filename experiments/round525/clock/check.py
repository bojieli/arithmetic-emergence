import numpy as np
from pathlib import Path
files=sorted(Path('data').glob('*.npz'))
assert len(files)==21
for f in files:
    x=np.load(f)['y']
    assert np.isfinite(x).all() and np.all(x[:,0]==np.arange(0,50001,2))
    assert np.all(x[:,5]<=x[:,6]) and np.all(x[:,6]<18.25)
    assert np.all(x[:,7]<100)
d=np.loadtxt('../../round490/standing/timing.txt.gz',skiprows=1)[:25001]
s=np.load('data/stand.npz')['y']
print('R490 repeat max absolute coherent differences',np.max(np.abs(d[:,[1,4,7]]-s[:,2:5]),axis=0))
r=np.load('data/ref0.npz')['y']
q=np.load('data/seed0.npz')['y']
print('independent initializer max absolute differences',np.max(np.abs(q-r[:,:9]),axis=0))
print('audit',len(files),'finite histories')
