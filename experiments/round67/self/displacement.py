from itertools import islice
from math import remainder
from pathlib import Path
import json
out={}
with open('../../round66/mesh/samples.txt') as raw,open('samples.txt') as tracked:
 for x,y in zip(islice(raw,180000,None),tracked,strict=True):
  r=list(map(float,x.split()))
  s=list(map(float,y.split()))
  assert r[0]==s[0] and r[2:8]==s[2:8]
  if r[3]:continue
  d=abs(remainder(r[8]-s[8],300))
  out.setdefault(str(r[0]),[]).append(d)
res={k:dict(maximum=max(a),rms=(sum(x*x for x in a)/len(a))**.5) for k,a in out.items()}
print(res)
Path('displacement.json').write_text(json.dumps(res,indent=1))
