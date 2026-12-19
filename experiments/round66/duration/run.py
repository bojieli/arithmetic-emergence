from pathlib import Path
from itertools import islice,groupby
from math import remainder
import json
def longest(mask):
 return max([len(list(g)) for k,g in groupby(mask) if k]+[0])
data={}
with Path('../mesh/samples.txt').open() as f:
 for l in islice(f,180000,None):
  v,u,N,m,t,a,b,o,c,x,y,tot,local,fixed,mirror=map(float,l.split())
  if v>0 and m<2:
   data.setdefault((v,m,a,b),[]).append((abs(remainder(c-o,300))>10,tot,local,fixed,mirror))
out={}
for v in [.25,.35,.45]:
 r=[]
 for a in range(5):
  for b in range(5):
   d=data[v,0,a,b];blank=data[v,1,a,b]
   assert len(d)==600
   test=[e and l>max(.5*T,2*f,2*g,bl[2]) for (e,T,l,f,g),bl in zip(d,blank)]
   r.append(dict(a=a,b=b,passed=test,maximum=longest(test),count=sum(test)))
 common=[all(x['passed'][j] for x in r) for j in range(600)]
 out[str(v)]=dict(all_times=[j+1 for j,h in enumerate(common) if h],longest=longest(common),rows=r)
 print(v,sum(common),longest(common),[(x['a'],x['maximum'],x['count']) for x in r if x['b']==1])
Path('results.json').write_text(json.dumps(out,indent=1))
