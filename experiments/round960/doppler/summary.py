import numpy as np
from pathlib import Path
def load(name):
 return np.array([list(map(float,row.split()[3:])) for row in Path(name+'.txt').read_text().splitlines()[1:]])
p=load('primary')
assert p.shape==(16,4)
for tag in ['coarse','half']:
 y=load(tag)
 assert y.shape==p.shape
 print('max abs changes',tag,'dipole sampling sum',np.max(abs(y-p),axis=0)[1:])
x=load('table')
for d,r in enumerate([240,300]):
 for k,w in enumerate(['post','late']):
  a=x[2*d+k::4];assert len(a)==4
  o,s,_,b,_,_,m,_,_,bc,mc,*_=a.T
  v=np.stack([o,o+s,o+s+b+m,o+s+bc+mc],axis=1)
  print(r,w,'RMS baseline, sampling, both R80, both Born-subtracted')
  print(np.sqrt(np.mean(v*v,axis=0)))
  print(v)
