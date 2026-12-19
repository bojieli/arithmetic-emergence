import json
from pathlib import Path
from collections import defaultdict
def load(p):return json.loads(p.read_text())
groups=defaultdict(list)
for f in sorted(Path('results/1782').glob('*/*.out')):
 refs=[load(Path('../../round1771/covariance/results')/f.parent.name/f.name.replace('1.5_','1.25_',1)),load(Path('../../round1782/transfer/results')/f.parent.name/f.name)]
 valid=all(x['core'] and x['far'] and x['charge']<.001 and x['retention']>=.5 and x['pre']<1e-8 and x['overlap']<1e-8 and (x['arm']>2 or (x['replay']<1e-8 and x['energy']<=1e-5)) for d in refs for x in d['rows'])
 path=Path('../../round1799/sensor/results/1768')/f.parent.name/f.name
 baseline={(r['arm'],r['local'],r['lag']):r for r in load(path)} if path.exists() else {}
 rows=load(f)
 assert len(rows)==30
 for r in rows:
  assert r['base']==refs[0]['sha256']
  if not r['arm']:continue
  if r['arm']<=2 and r['lag']<=300 and baseline:
   b=baseline[r['arm'],r['local'],r['lag']]
   for k in ['direct','absolute']:assert abs(r[k][0]-b[k][0])<.1
  groups[tuple(f.stem.split('_')[1:3]),r['lag'],r['arm']>2,r['local']].append((valid and r['valid'],r['absolute'][0],r['direct'][0],r['peak'],r['spread']))
for k,v in sorted(groups.items()):
 print(*k,len(v),sum(x[0] for x in v),sum(x[0] and max(x[1:3])<=500 and max(x[3:])<=.05 for x in v),*[round(max(x[i] for x in v),6) for i in range(1,5)])
