import json
from pathlib import Path
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 ref=Path('../../round1745/transfer')/f
 for site in ['core','sensor']:
  for matched in [False,True]:
   g=[r for r in rows if r['site']==site and r['matched']==matched]
   assert [r['i'] for r in g]==list(range(5))
   if matched:assert g[0]['peak']<1e-8 and max(g[0]['short'])<1e-4
   elif ref.exists():
    base=[r for r in json.loads(ref.read_text()) if r['site']==site and r['n']==6]
    for a,b in zip(g,base,strict=True):
     assert abs(a['peak']-b['peak'])<1e-8 and abs(max(a['short'])-max(b['short']))<1e-5
   print(f.parts[1],f.stem,site,matched,all(r['valid'] and r['forward'] for r in g),max(r['over'] for r in g),round(g[0]['peak'],6),round(max(r['peak'] for r in g[1:]),6),round(max(max(r['short']) for r in g),3),ref.exists())
