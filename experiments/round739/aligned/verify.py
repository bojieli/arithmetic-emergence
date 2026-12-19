import numpy as np,sys
from pathlib import Path
sys.path.insert(0,'../../round718/mixing')
from cell import G,indices,steps
L=indices(steps.values())
ok=np.zeros((125,125),bool)
ok[np.arange(125),L]=True
assert Path('volume.cu').read_text().count("map[(2-j)*D+")==2
for p in sorted(Path('../../round733/bands').glob('*.map')):
 n=int(p.stem.split('_')[1]);a=np.fromfile(p,np.uint8).reshape(3,n,n,n)
 for j in range(3):
  path=a[2-j].swapaxes(0,j)
  assert ok[path[:-1],path[1:]].all()
 print(p,'passes')
