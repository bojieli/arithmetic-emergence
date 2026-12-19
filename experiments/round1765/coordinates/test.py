import numpy as np,re
from pathlib import Path
from recover import recover
s=Path('../../round1760/medium/graph.h').read_text()
g=np.zeros((125,125),bool)
for k in ['nx','px','ny','py']:
 v=np.fromstring(re.search(k+r'\[125\]=\{([^}]+)',s)[1],sep=',',dtype=int)
 g[np.arange(125),v]=True
rng=np.random.default_rng(1765)
for _ in range(100):
 p=rng.permutation(125);a=g[np.ix_(p,p)]
 assert recover(a) is not None
 while True:
  i,j=rng.integers(125,size=2);k=rng.choice(np.flatnonzero(a[i]));l=rng.choice(np.flatnonzero(a[j]))
  if len({i,j,k,l})==4 and not a[i,j] and not a[k,l]:break
 a[i,k]=a[k,i]=a[j,l]=a[l,j]=False
 a[i,j]=a[j,i]=a[k,l]=a[l,k]=True
 assert recover(a) is None
for shifts in [(1,2),(1,25)]:
 a=np.zeros_like(g)
 for v in shifts:
  for i in range(125):a[i,(i+v)%125]=a[(i+v)%125,i]=True
 assert recover(a) is None
print('100 permutations and 102 negative controls passed')
