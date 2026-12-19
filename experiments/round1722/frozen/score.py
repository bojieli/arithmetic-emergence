from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 run=f.parts[1]
 rows=json.loads(f.read_text())
 for site in ['core','sensor']:
  g=[r for r in rows if r['site']==site and r['n']==4]
  if f.name.endswith('4401.out') and run in ['1676','1692','1710']:
   ref=Path('../../round'+{'1676':'1719/state','1692':'1720/paired','1710':'1721/quarter'}[run])/f
   if ref.exists():
    expected=[r for r in json.loads(ref.read_text()) if r['site']==site and r['n']==4]
    assert max(abs(a-b) for r,q in zip(g,expected) for a,b in zip(r['short'],q['short']))<1e-5
  print(run,f.stem,site,all(r['valid'] and r['forward'] for r in g),*[round(max(r['short']),2) for r in g],round(max(max(r['long']) for r in g),2))
