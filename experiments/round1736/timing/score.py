from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 run=f.parts[1]
 rows=json.loads(f.read_text())
 for site in ['core','sensor']:
  g=[r for r in rows if r['site']==site and r['n']==4]
  print(run,f.stem,site,all(r['valid'] and r['forward'] for r in g),*[round(max(r['short']),2) for r in g],round(max(max(r['long']) for r in g),2))

