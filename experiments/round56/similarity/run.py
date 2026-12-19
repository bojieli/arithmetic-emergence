from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from pathlib import Path
import json
models={'log':lambda a:1,'linear':lambda a:a,'square':lambda a:2*a*a,'cubic':lambda a:3*a**3,'saturation':lambda a:a/(1+a)**2,'mixture':lambda a:a+2*a*a}
def optimum(ratios):
 lo,hi=min(ratios),max(ratios)
 c=2/(lo+hi)
 err=max(abs(c*r-1) for r in ratios)
 assert err==(hi-lo)/(hi+lo)
 return dict(error=float(err),scale=float(c))
inputs=[(s*s,Q(r),Q(s,r)) for s,r in product([1,2,4,8],[8,16,32,64])]
groups=defaultdict(list)
for E,r,a in inputs:groups[a].append(1/(r*a*a))
out={k:optimum([f(a)/(r*a*a) for E,r,a in inputs]) for k,f in models.items()}
out['unrestricted']={str(k):optimum(v) for k,v in sorted(groups.items())}
out['worst']=max(t['error'] for t in out['unrestricted'].values())
assert out['worst']==float(Q(7,9))
for E,r,a in inputs:
 assert E/r**2==a*a
 # The standard derivative is taken at fixed E.
 assert E/r**2==(E/r)/r
 # For a traveling envelope, derivative magnitude equals A/r.
 slope=a/r
 assert a**3/slope==E/r
assert out['linear']['error']==float(Q(7,9))
Path('results.json').write_text(json.dumps(out,indent=2))
print(out)
