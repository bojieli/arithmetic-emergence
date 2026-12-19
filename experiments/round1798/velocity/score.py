from pathlib import Path
import json
from collections import defaultdict
groups=defaultdict(lambda:defaultdict(list))
for f in Path('results').glob('*/*/*.out'):
 rows=json.loads(f.read_text())
 assert len(rows)==40 and len({(r["site"],r["arm"],r["lag"],r["pullback"]) for r in rows})==40
 ref=Path('../../round1796/short')/f
 base={(r['site'],r['arm']):r for r in json.loads(ref.read_text()) if r['lag']==300 and not r['smooth']} if ref.exists() else {}
 for r in rows:
  if not r['pullback'] and r['lag']==300 and base:
   b=base[r['site'],r['arm']]
   assert b['base']==r['base'] and b['valid']==r['valid']
   for k in ['absolute','direct']:assert abs(r[k][0]-b[k][0])<1e-6
  if not r['arm']:continue
  groups[tuple(f.stem.split('_')[1:3]),r['width'],r['pullback'],r['lag']][f.stem,r['arm']].append(r)
for k,v in sorted(groups.items()):
 assert all(len(g)==2 for g in v.values())
 def valid(g):return all(r['valid'] for r in g)
 def rate(g):return valid(g) and all(max(r['absolute'][0],r['direct'][0])<=500 for r in g)
 def joint(g):return rate(g) and all(max(r['peak'],r['spread'])<=.05 for r in g)
 vals=[r for g in v.values() for r in g]
 peak=max(vals,key=lambda r:r['direct'][0])
 print(*k,len(v),*[sum(func(g) for g in v.values()) for func in (valid,rate,joint)],*[round(max(r[j][0] for r in vals),4) for j in ('absolute','direct')],round(max(r['spread'] for r in vals),6),peak['site'],*peak['direct'][1:])
