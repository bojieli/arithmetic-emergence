from pathlib import Path
import json
from collections import defaultdict
groups=defaultdict(list)
for f in sorted(Path('results/1782').glob('*/*.out')):
 rows=json.loads(f.read_text())
 assert len(rows)==20
 refs=[json.loads((Path('../../round1771/covariance/results')/f.parent.name/f.name.replace('1.5_','1.25_',1)).read_text()),json.loads((Path('../../round1782/transfer/results')/f.parent.name/f.name).read_text())]
 valid=all(r['retention']>=.5 and r['core'] and r['far'] and r['overlap']<1e-8 and r['pre']<1e-8 and r['charge']<.001 and (r['arm']>2 or (r['energy']<=1e-5 and r['replay']<1e-8)) for x in refs for r in x['rows'])
 for arm in range(1,5):
  for lag in (300,600):
   g=[r for r in rows if r['arm']==arm and r['lag']==lag]
   assert {r['site'] for r in g}=={'core','sensor'} and all(r['base']==refs[0]['sha256'] for r in g)
   groups[tuple(f.stem.split('_')[1:3]),lag,arm>2].append([valid and all(r['valid'] for r in g),max(r['absolute'][0] for r in g),max(r['direct'][0] for r in g),max(r['peak'] for r in g),max(r['spread'] for r in g)])
for k,g in sorted(groups.items()):
 print(*k,len(g),sum(x[0] for x in g),sum(x[0] and max(x[1:3])<=500 and max(x[3:])<=.05 for x in g),*[round(max(x[i] for x in g),6) for i in range(1,5)])
