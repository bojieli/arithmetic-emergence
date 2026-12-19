from pathlib import Path
import json,math
def norm(v):return math.sqrt(sum(x*x for x in v))
def err(a,b):
 return norm([u-v for u,v in zip(a,b,strict=True)])/norm(a)
summary={}
for run,other in [(1767,1774),(1768,1775)]:
 for f in sorted(Path(f'results/{run}').glob('*/*.out')):
  paired=Path(f'results/{other}')/f.parent.name/f.name
  if not paired.exists():continue
  rows=json.loads(f.read_text())+json.loads(paired.read_text())
  good=True
  for site in ['core','sensor']:
   a=sorted((r for r in rows if r['site']==site),key=lambda r:r['w'])
   assert [r['w'] for r in a]==[576,1152,2304,3456]
   e=[err(x['curve'],y['curve']) for x,y in zip(a,a[1:])]
   ok=all(r['ok'] for r in a)
   good &= ok and e[-1]<.25
   print(f.stem,site,ok,*[round(x,4) for x in e],[[round(z,6) for z in r['peak']] for r in a])
  summary.setdefault(tuple(f.stem.split('_')[:3]),[]).append(good)
for k,v in summary.items(): print(k,sum(v),len(v))
