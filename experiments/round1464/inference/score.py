import json,csv
from pathlib import Path
data={}
for f in Path('results').glob('*/*/*.out'):
 rows=json.loads(f.read_text())
 assert len(rows)==20
 for r in rows:
  k=tuple(r[s] for s in ['h','dt','noise','window','seed','component','eps'])
  assert k not in data
  data[k]=r
print(len(data)//20,'of 24 batches')
if data:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,next(iter(data.values())).keys());w.writeheader();w.writerows(data.values())
 for key in sorted({k[:4] for k in data}):
  g={k[4:]:r for k,r in data.items() if k[:4]==key}
  seeds=sorted({k[0] for k in g})
  def passed(s,c,win):
   h,d,n,_=key
   return all(data[h,d,n,win,s,arm,e]['combined'] for arm,e in [('zero',0),(c,.006),(c,-.006)])
  print(*key,len(seeds),'control inference',sum(g[s,'zero',0]['inferred'] for s in seeds),'false graphs',sum(r['graphOK'] and not r['graphExact'] for r in g.values()),'full,perp',*[sum(passed(s,c,key[-1]) for s in seeds) for c in ['full','perpendicular']],'lost vs 1200',*[sum(passed(s,c,1200) and not passed(s,c,key[-1]) for s in seeds) for c in ['full','perpendicular']])
