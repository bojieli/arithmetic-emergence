import csv,json,statistics
from pathlib import Path
data={}
for p in Path('results').glob('*/*/*.out'):
 q=Path('../../round1464/inference')/p
 if not q.exists():continue
 old=[r for r in json.loads(q.read_text()) if r['window']==4800]
 rows=json.loads(p.read_text())
 assert len(rows)==20 and len(old)==10
 for r,b in zip(rows,old*2,strict=True):
  for key,val in b.items():
   if r['method']=='filtered' and key in ('readout','timing','combined','error'):continue
   if isinstance(val,float):assert abs(r[key]-val)<1e-7
   else:assert r[key]==val
  k=tuple(r[s] for s in ['h','dt','noise','method','seed','component','eps'])
  assert k not in data
  data[k]=r
print(len(data)//20,'of 24 batches')
if data:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,next(iter(data.values())).keys());w.writeheader();w.writerows(data.values())
 for key in sorted({k[:3] for k in data}):
  seeds=sorted({k[4] for k in data if k[:3]==key})
  for arm in ['perpendicular','full']:
   def group(m,s):return [data[key+(m,s,a,e)] for a,e in [('zero',0),(arm,.006),(arm,-.006)]]
   methods=['baseline','filtered']
   b,c=[{s for s in seeds if all(r['combined'] for r in group(m,s))} for m in methods]
   errors=[(r['error'],u['error']) for s in seeds for r,u in zip(*(group(m,s) for m in methods)) if r['error'] is not None and u['error'] is not None]
   print(*key,arm,len(seeds),len(b),len(c),'lost',sorted(b-c),'joint',len(errors),'medians',*[statistics.median(v) for v in zip(*errors)])
