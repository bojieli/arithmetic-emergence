import json
from pathlib import Path
for f in sorted(Path('results').glob('*/*/*.out')):
 ref=Path('../../round1751/train/results')/f.parent.name/f.name.replace('1.5_','1.25_',1)
 rows=json.loads(f.read_text())
 assert len(rows)==8
 for r in rows:
  assert r['base']==json.loads(ref.read_text())['sha256']
  print(f.stem,r['site'],r['arm'],r['start'],r['valid'],*[round(r[k],5) for k in ['ref','peak','same','worst','at']],*[round(v,5) for v in r['gain'] or r['rates']])
