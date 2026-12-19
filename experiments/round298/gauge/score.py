from paths import hist,affine
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
import json
r=json.loads(Path('counts.json').read_text())
across=defaultdict(list)
for tag,values in r.items():
 for v in values:
  assert v[:7]==[0,4,0,28,0,232,0]
  across[affine(tuple(map(int,tag)))].append(v[7])
print({b:sorted(set(v)) for b,v in across.items()})
errs=defaultdict(list)
for line in Path('pulse.dat').read_text().splitlines():
 L=line.split()
 f=tuple(map(int,L[0]));d=int(L[1]);A=float(L[2]);a,b=map(int,L[3:5]);v=list(map(float,L[5:]))
 target=[k*(.04*.20890894205034952/d**2)**(a+b) for k in hist(f)[a,b]]
 er=max(abs(x-y) for x,y in zip(v,target))/max(target)
 errs[A].append(er)
for A,v in errs.items():print(A,max(v))
assert max(errs[1.e-7])<.001
