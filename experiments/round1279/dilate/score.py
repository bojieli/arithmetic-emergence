from pathlib import Path
import math,csv,cmath
for f in sorted(Path('.').glob('*_*.csv')):
 s,h,q,F=map(float,f.stem.split('_'))
 with f.open() as stream:
  a=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(stream)]
 assert len(a)==1+1536*s*s and all(r['t']==i*.5 and all(map(math.isfinite,r.values())) for i,r in enumerate(a))
 def drift(key):
  return max(abs(r[key]/a[0][key]-1) for r in a)
 fixed=min(x['inner']/a[0]['non'] for x in a)
 start=min(x['scaled']/a[0]['non'] for x in a)
 current=min(x['scaled']/x['non'] for x in a)
 good=min(start,current)>=.5 and drift('charge')<.001
 stats=[]
 for k in 'ab':
  z=[complex(x[k+'r'],x[k+'i']) for x in a]
  inc=[cmath.phase(v*u.conjugate()) for u,v in zip(z,z[1:])]
  low=min(map(abs,z))/abs(z[0])
  stats.extend([low,min(inc),max(inc)])
  good=good and low>.05 and min(inc)>0 and max(inc)<math.pi
 print(f.stem,good,*[f'{v:.7g}' for v in [fixed,start,current,drift('charge'),drift('total'),*stats]])
