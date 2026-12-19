from score import *
# Start with equal visits, insert a pair of inverse steps at selected offset once.
# Compare to another exact balanced word of same length by taking 125 repeated inserts.
nei=np.array([[c.I[c.mul(s,g)] for s in c.steps.values()] for g in c.G])
Z=1/c.b[P]
for tag in ['weak','mixed','pure']:
 for alpha in [0,.6,.9,.99]:
  u=(1-alpha)*load(tag)+alpha/125
  q=Z@u
  m,t=np.unravel_index(np.argmax(q[:,None]+q[nei]),nei.shape)
  n=nei[m,t]
  a=(Z[m]+Z[n])/2
  for r in range(1,100000):
   k=r+2
   delta=k0*(a-1/k0)*2/k
   change=-u@(delta/(1+delta))
   if change< -1e-12:break
  else:raise AssertionError()
  r*=2; k=r+2;delta=k0*(a-1/k0)*2/k;change=-u@(delta/(1+delta));assert change<0
  path=c.a*r
  j=path.index(c.G[m])
  path=path[:j]+[c.G[m],c.G[n]]*125+path[j:]
  ix=np.array([c.I[v] for v in path])
  assert np.all((nei[ix]==np.roll(ix,-1)[:,None]).any(1))
  # The balanced comparison repeats the unedited tour k times.
  assert len(ix)==125*k
  cost=u@(1/(np.bincount(ix,minlength=125)@Z/len(ix)))/k0-1
  assert abs(cost-change)<1e-12
  print('detour',tag,alpha,m,n,len(ix),cost)
