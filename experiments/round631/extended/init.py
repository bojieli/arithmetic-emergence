import numpy as np,sys
sys.path.insert(0,'../../round600/abelian')
from bands import make
for fam in ('mixed','weak'):
 for mode,C in [('uniform',make(1)[1]),('swap',np.load('../../round609/commuting/Cswap.npy'))]:
  name=fam+'_'+mode
  a=np.fromfile('../../round609/commuting/'+name+'.bin').reshape(4,125,1601)[:2,:,::4].copy()
  r=np.arange(401)
  idx=np.stack([np.roll(np.arange(125).reshape(5,5,5),tuple(p),(0,1,2)).ravel()[np.flatnonzero(abs(C[0])>1e-12)] for p in -np.indices((5,5,5)).reshape(3,-1).T])
  w=C[0,idx[0]]
  assert len(w)==31 and np.max(abs(np.take_along_axis(C,idx,axis=1)-w))<1e-12
  print(name,np.max(abs(a.reshape(2,25,5,-1).ptp(axis=1))) if False else np.max(np.ptp(a.reshape(2,25,5,-1),axis=1)))
  a=np.tile(a.reshape(2,25,5,-1).mean(1),(1,25,1))
  for eps in (1e-5,1e-7,0):
   x=a+eps*np.random.default_rng(620).normal(size=(2,125,1))*np.array([1,.4])[:,None,None]*np.exp(-r*r/288)
   with open(f'{name}_{eps}.bin','wb') as f:
    idx.astype('i').tofile(f);w.tofile(f);np.concatenate((x*r,np.repeat(x[:,:,-1:]*400,400,axis=2)),axis=2).tofile(f)
