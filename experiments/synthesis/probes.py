"""Enumerate the tight example analytically reducing the unused coordinates."""
import math,itertools,json
from pathlib import Path
out=[]
for q in range(2,16):
    p=next(k for k in range(2,q+1) if q%k==0)
    hit=sum((h*x*(q//p))%q!=0 for h,x in itertools.product(range(q),repeat=2))
    assert hit*p**2==(p-1)**2*q**2
    out.append([q,hit,q*q])
(Path(__file__).parent/'probes.json').write_text(json.dumps(out)+'\n')
