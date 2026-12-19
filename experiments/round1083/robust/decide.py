import numpy as np
from pathlib import Path
def classify(obs,models,e):
 # For sorted rows, possible column ranges are intervals. Use earliest free index.
 flags=[]
 for b in models:
  ok=np.ones(len(obs),bool)
  for i,t in enumerate(b):
   l=np.searchsorted(t,obs[:,i]-e-1.e-10)
   r=np.searchsorted(t,obs[:,i]+e+1.e-10,side='right')
   p=np.arange(l.shape[-1])
   match=p+np.maximum.accumulate(l-p,axis=1)
   ok &= (match<r).all(axis=1)
  flags.append(ok)
 return np.array(flags).T
for p in sorted(Path('draw').glob('*.npz')):
 d=np.load(p);n=int(d['n'])
 # The tagged source is not needed. Each template has maximum 1.
 models=np.sort(np.load(f'bank{n}.npy'),axis=-1)
 z=classify(np.sort(d['obs'],axis=-1),models,float(d['e']))
 np.save('locked/'+p.stem+'.npy',z)
