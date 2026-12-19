import json
from pathlib import Path
from collections import defaultdict
groups=defaultdict(list)
for f in Path('results').glob('*/*/*.out'):
 ref=Path('../../round1777/absolute')/f
 baseline={(r['arm'],r['site']):r for r in json.loads(ref.read_text())} if ref.exists() else {}
 rows=json.loads(f.read_text())
 assert len(rows)==24
 for r in rows:
  if r['stage']=='all' and baseline:
   b=baseline[r['arm'],r['site']]
   assert abs(b['spread']-r['spread'])<1e-8 and b['base']==r['base']
  groups[tuple(f.stem.split('_')[1:3]),r['width'],r['stage'],r['site']].append(r)
for k,v in sorted(groups.items()):
 sums=[sum(r['rms'][j]**2 for r in v) for j in (1,2,3)]
 print(*k,len(v),all(r['valid'] for r in v),*[round(s/sum(sums),4) for s in sums],round(max(r['spread'] for r in v),5))
