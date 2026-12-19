import numpy as np
from pathlib import Path
cases=['top','high','low','bottom','selected']
blocks={}
for name in cases:
 p=Path(name+'.txt')
 if not p.exists() or not p.stat().st_size:continue
 a=np.loadtxt(p,ndmin=2)
 assert a.shape[1]==9 and np.all(np.isfinite(a)) and np.all(a[:,0]==50*np.arange(len(a)))
 print(name,'T',a[-1,0],'initial',a[0,3])
 if name=='selected':
  ref=np.loadtxt('../../round675/open/main.txt');n=min(len(a),len(ref))
  assert np.allclose(ref[:n,:8],a[:n,:8],rtol=1e-8,atol=1e-9)
 for t in [40000,200000]:
  if a[-1,0]<t:continue
  b=a[(a[:,0]>t-10000)&(a[:,0]<=t),1:4].mean(0)
  print(name,t,b)
  blocks[name,t]=b
for t in [40000,200000]:
 if all((n,t) in blocks for n in cases[:4]):
  b=np.stack([blocks[n,t] for n in cases[:4]])
  print(t,'relative gaps',b[:2].mean(0)/b[2:].mean(0)-1)
