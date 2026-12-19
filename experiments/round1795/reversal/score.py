from pathlib import Path
import json
for f in sorted(Path('results/1780').glob('*/*.out')):
 ref=Path('../../round1771/covariance/results')/f.parent.name/f.name
 digest=json.loads(ref.read_text())['sha256']
 rows=json.loads(f.read_text())
 assert len(rows)==16 and all(r['ref']==digest for r in rows)
 for stage in ('pulse','late'):
  for site in ('core','sensor'):
   g=sorted([r for r in rows if r['stage']==stage and r['site']==site],key=lambda r:r['arm'])
   assert [r['coef'] for r in g]==[2,.5,-.5,-1]
   for k in ['elapsed','rate']:
    valid=all(r['valid'] for r in g)
    print(f.stem,stage,site,k,valid,valid and all(abs(r[k][0]/r['coef']-1)<=.2 and r[k][1]<=.2 for r in g),*[round(r[k][0],4) for r in g],round(max(r[k][1] for r in g),5))
