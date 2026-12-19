from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 p=Path('../../round1693/memory')/f
 checked=p.exists() and all(r['valid'] for r in json.loads(p.read_text()))
 print(f,'overlap and gates',checked)
 for r in json.loads(f.read_text()):
  b=r['best']
  if not b:continue
  i,j,k,l=b['intervals']
  assert l-k>j-i>=r['lag']
  a,c,d,e=b['phases']
  assert all(y>=x for x,y in zip(a,d)) and all(y>=x for x,y in zip(e,c))
  assert abs(b['ppm']-1e6*((l-k)-(j-i))/(l-k+j-i))<1e-6
  if b['ppm']>500:print(r['site'],r['avg'],r['modes'],r['lag']//2,r['valid'],round(b['ppm'],3),b['arms'],[14900+i/2 for i in (i,j,k,l)])
