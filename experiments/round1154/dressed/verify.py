import numpy as np
s=np.loadtxt('results.log')
l=np.loadtxt('long.log')
assert s.shape==(48,9) and l.shape==(12,11)
assert np.isfinite(s).all() and np.isfinite(l).all()
sel=s[(s[:,1]==70)&(s[:,2]==8)&(s[:,3]==1)]
assert len(sel)==8 and min(sel[:,-1])>5
for u,w,b,d,x,y,*r in l:
 if w==70 and b>0:
  v=s[(s[:,:6]==[u,w,d,b,1,.05]).all(axis=1)]
  np.testing.assert_allclose(v[0,6:8],[x,y],rtol=1e-7)
print('min short gain',min(sel[:,-1]),'long b=.1',l[l[:,2]==.1,8])
