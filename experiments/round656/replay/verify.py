import numpy as np
from pathlib import Path
for d in sorted(Path('data').glob('*/*')):
 r=d.parent.name
 root=next(Path('../..').glob('round'+r+'/*/'))
 for f in sorted(d.glob('*.txt'))+sorted(d.glob('*.dat')):
  ref=root/f.name
  if not ref.exists():print('missing',ref);continue
  a=np.loadtxt(f,ndmin=2);b=np.loadtxt(ref,ndmin=2)
  n=min(len(a),len(b))
  print(r,d.name,f.name,len(a),len(b),np.max(abs(a[:n]-b[:n])))
  assert np.allclose(a[:n],b[:n],rtol=1e-10,atol=1e-14)
