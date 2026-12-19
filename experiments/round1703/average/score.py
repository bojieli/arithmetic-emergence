from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 for site in ['core','sensor']:
  g=[r for r in rows if r['site']==site]
  e=[max(r['short']) for r in g]
  if f.name=='1.25_0.5_0.125_1_1_4401.out':
   ref=next(r for r in json.loads(Path('fit.json').read_text()) if r['site']==site)
   assert ref['E']-1e-4<=max(e[:3])<=ref['max']+1e-4
  print(f.stem,site,all(r['ok'] for r in g),*[round(x,3) for x in e],'long',round(max(max(r['standard']) for r in g),3))
