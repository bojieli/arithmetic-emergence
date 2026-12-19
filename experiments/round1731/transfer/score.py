import json
from pathlib import Path
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 for site in ['core','sensor']:
  for matched in [False,True]:
   for n in [0,4]:
    g=[r for r in rows if r['site']==site and r['matched']==matched and r['n']==n]
    assert len(g)==5
    print(f.stem,site,matched,n,all(r['valid'] and r['forward'] for r in g),max(r['over'] for r in g),*[round(max(r['short']),3) for r in g],round(max(max(r['long']) for r in g),3))
