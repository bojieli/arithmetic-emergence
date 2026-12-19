from pathlib import Path
import json
from collections import defaultdict
groups=defaultdict(lambda:defaultdict(list))
for f in Path('results').glob('*/*/*.out'):
 rows=json.loads(f.read_text())
 assert len(rows)==20 and len({(r["site"],r["arm"],r["lag"],r["local"]) for r in rows})==20
 ref=Path('../../round1792/shape/results')/f.parent.name/f.name.replace('1.5_','1.25_',1)
 for r in rows:
  if ref.exists():assert r['base']==json.loads(ref.read_text())['sha256']
  if not r['arm']:continue
  groups[tuple(f.stem.split('_')[1:3]),r['exponent'],r['local'],r['lag']][f.stem,r['arm']].append(r)
for k,v in sorted(groups.items()):
 assert all(len(g)==1 for g in v.values())
 def valid(g):return all(r['valid'] for r in g)
 def rate(g):return valid(g) and all(max(r['absolute'][0],r['direct'][0])<=500 for r in g)
 def joint(g):return rate(g) and all(max(r['peak'],r['spread'])<=.05 for r in g)
 vals=[r for g in v.values() for r in g]
 peak=max(vals,key=lambda r:r['direct'][0])
 print(*k,len(v),*[sum(func(g) for g in v.values()) for func in (valid,rate,joint)],*[round(max(r[j][0] for r in vals),4) for j in ('absolute','direct')],round(max(r['spread'] for r in vals),6),peak['site'],*peak['direct'][1:])
