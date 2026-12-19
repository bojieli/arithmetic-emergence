from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 for site in ['core','sensor']:
  g=[r for r in rows if r['site']==site]
  e=[max(r['short']) for r in g]
  print(f.stem,site,all(r['ok'] for r in g),*[round(x,3) for x in e],'long',round(max(max(r['standard']) for r in g),3))
