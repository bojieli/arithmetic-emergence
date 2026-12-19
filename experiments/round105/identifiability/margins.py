from itertools import combinations
from array import array
from pathlib import Path
import json
data={}
for p in sorted(Path('../overlap/samples').glob('*.bin')):
 a,b,k=map(int,p.stem)
 y=array('d',p.read_bytes())
 data[p.stem]=[y[i+84:i+168] for i in range(0,len(y),168)]
assert len(data)==84
def product(c):return int(c[0])*int(c[1])%5
out={}
for size in [1,8,84]:
 idx=[i*84//size for i in range(size)]
 pairs={(a,b):0 for a,b in combinations(data,2) if product(a)!=product(b)}
 rows=[]
 for t in range(25):
  best=dict.fromkeys(data,1e99)
  for (a,b),prev in pairs.items():
   x,y=data[a][t],data[b][t]
   dist=max(prev,max(abs(x[i]-y[i]) for i in idx))
   pairs[a,b]=dist
   best[a]=min(dist,best[a]);best[b]=min(dist,best[b])
  rows.append([t,min(best.values()),min(pairs,key=pairs.get),*[sum(v>2*e for v in best.values()) for e in [1e-12,1e-9,1e-6]]])
  if t in [8,16,19,20,24]:print(size,rows[-1])
 out[size]=rows
print(len(pairs))
Path('results.json').write_text(json.dumps(out,indent=1))
