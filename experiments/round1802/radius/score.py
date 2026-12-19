import json
from pathlib import Path
for f in sorted(Path('results/1782').glob('*/*.out')):
 ref=Path('../../round1771/covariance/results')/f.parent.name/f.name.replace('1.5_','1.25_',1)
 rows=json.loads(f.read_text())
 assert len(rows)==4
 for r in rows:
  assert r['ref']==json.loads(ref.read_text())['sha256']
  print(f.stem,r['arm'],r['modified'],r['valid'],*[round(r[k],7) for k in ['signal','fixed','moving','ratio']])
