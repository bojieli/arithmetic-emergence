from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 ref=Path('../../round'+str(int(f.parts[1])-7))/'slow/results'/f.parent.name/f.name
 digest=json.loads(ref.read_text())['sha256']
 rows=json.loads(f.read_text())
 assert all(r['ref']==digest for r in rows)
 for site in ['core','sensor']:
  g=[r for r in rows if r['site']==site]
  print(f.stem,site,all(r['valid'] for r in g),*[round(r['error'],5) for r in g])
