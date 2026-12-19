from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 for site in ['core','sensor']:
  for n in [0,2,4]:
   g=[r for r in rows if r['site']==site and r['n']==n]
   e=[max(r['short']) for r in g]
   if n and f.parts[1]=='1676' and f.name=='1.25_0.5_0.125_1_1_4401.out':
    ref=next(r for r in json.loads(Path('fit.json').read_text()) if r['site']==site and r['n']==n)
    assert ref['E']-1e-4<=max(e[:3])<=ref['max']+1e-4
   print(f.stem,site,n,all(r['valid'] and r['forward'] for r in g),*[round(x,2) for x in e],round(max(max(r['long']) for r in g),2))
