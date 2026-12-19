import json,csv,statistics
from pathlib import Path
rows=[]
for p in Path('results/1429').glob('*/*.out'):
 _,h,d,_,_,s=p.stem.split('_')
 r=dict(h=float(h),dt=float(d),seed=int(s),**json.loads(p.read_text()))
 q=Path('results/1466')/p.parent.name/p.name
 if q.exists():
  x=json.loads(q.read_text())
  assert max(abs(x[k]-r[k]) for k in ['C','norm','scale'])<1e-9
  r.update(x)
 rows.append(r)
assert len({(r['h'],r['dt'],r['seed']) for r in rows})==len(rows)
print(sum('raw' in r for r in rows),'of 24 batches',len(rows),'predictions')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,max(rows,key=len));w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['dt']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'])==k]
  b=[r for r in g if 'raw' in r]
  print(*k,len(g),statistics.median(r['scale'] for r in g),len(b),sum(r['offset']<r['raw'] for r in b),sum(r['centered']<.5 for r in b))
