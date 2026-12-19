from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 run=f.parts[1]
 ref=Path('../../round1752/forecast' if run=='1751' else '../../round1745/transfer')/f
 for site in ['core','sensor']:
  g=[r for r in json.loads(f.read_text()) if r['site']==site]
  assert len(g)==5
  if ref.exists():
   b=[r for r in json.loads(ref.read_text()) if r['site']==site and r['n']==6]
   if run=='1751':b=b[0]['metrics']
   for x,y in zip(g,b,strict=True):
    assert x['i']==y['i'] and max(abs(v-w) for v,w in zip(x['rates'][-1],y['short']))<1e-5
  (lag,i,j,v),arm,m=max((w,r['i'],m) for r in g for m,w in enumerate(r['spans']))
  print(run,f.stem,site,all(r['valid'] and r['forward'] for r in g),*[round(max(max(r['rates'][k]) for r in g),3) for k in range(5)],lag*.5,arm,m,1204+i*.5,1204+j*.5,round(v,3),ref.exists())
