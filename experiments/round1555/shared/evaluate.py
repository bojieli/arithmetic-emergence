from pathlib import Path
import json,csv
base=Path('../../round1553/interior')
rows=[]
for f in sorted(Path('results/1334').glob('*/*.out')):
 prev=json.loads((base/f).read_text())
 a=json.loads(f.read_text())
 for r,x,y in zip(prev,a[::2],a[1::2],strict=True):
  assert all(r[k]==x[k] for k in ['seed','target','accepted','exact'])
  if x['accepted']:assert abs(x['value']-r['value'])<1e-9
  rows.append(dict(seed=r['seed'],target=r['target'],**{t['method']+k:v for t in (x,y) for k,v in t.items() if k not in ['seed','target','method']}))
assert len({(r['seed'],r['target']) for r in rows})==len(rows)==40
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
for level in sorted({r['target'] for r in rows}):
 g=[r for r in rows if r['target']==level]
 for tag in ['old','shared']:
  print(level,tag,*[sum(r[tag+k] for r in g) for k in ['missed','missing','symmetric','accepted','exact','speed']],min(r[tag+'gap'] for r in g))
