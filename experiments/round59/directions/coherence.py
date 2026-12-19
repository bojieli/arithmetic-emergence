"""Supplementary coherence and cancellation diagnostic of recorded moving disk."""
from run import *
from functools import lru_cache
from statistics import median
@lru_cache(None)
def sites(m,x,w):
 return sum((.2*math.remainder(i-x,m))**2+(.2*math.remainder(j-w,300))**2<=25
       for i in range(m) for j in range(300))
def stats(group):
 rows=[]
 for r in group:
  x,w=r['positions'][2:]
  n=sites(r['m'],x,w)
  ratio=r['magnitude']**2/(n*r['plane']['local'])
  assert 0<=ratio<=1+1e-9
  rows.append(dict(a=r['a'],b=r['b'],coherence=ratio,disk_size=n,correct=r['correct'],plane=r['plane']['local'],magnitude=r['magnitude']))
 return rows
out=[]
for axis,m in [(0,150),(0,300),(1,300),(2,300)]:
 if not Path(f'{axis}-{m}.txt').exists():continue
 rows=load(axis,m)
 for t in range(180,301,15):
  group=[r for r in rows.values() if not r['blank'] and r['tick']==t]
  cases=stats(group)
  z=dict(axis=axis,m=m,t=t,records=cases)
  for s in ('correct','incorrect'):
   g=[r for r in cases if r['correct']==(s=='correct')]
   z[s]={k:median(r[k] for r in g) for k in ('coherence','plane','magnitude')} if g else None
  if z['incorrect']:print(axis,m,t//5,z['correct'],z['incorrect'])
  out.append(z)
if len(out)==36:Path('coherence.json').write_text(json.dumps(out,indent=1)+'\n')
