import itertools,json,math
from pathlib import Path
r=json.loads(Path('rules.json').read_text())
tags=list(r['classes'])
times=list(range(4,33,4))
def D(u,v):
 def norm(x):return math.sqrt(sum(a*a for a in x))
 a,b=norm(u),norm(v)
 return min(norm([x/a-s*y/b for x,y in zip(u,v)]) for s in (-1,1))
def choose(vals):
 def row(key,timeset):return [vals[key][str(t)] for t in timeset]
 ref=r['ref']
 plans={}
 for k in (2,3,4):
  def gap(c):
   v=row(ref,c)
   return min((D(row(tag,c),v),tag) for tag in tags if tag!=ref)
  best=max(itertools.combinations(times,k),key=lambda c:gap(c)[0])
  g,lim=gap(best)
  plans[str(k)]=dict(times=list(best),target=row(ref,best),radius=g/2,limiting=lim)
 return plans
if __name__=='__main__':
 p=choose(r['values'])
 print(p)
 Path('original.json').write_text(json.dumps(p,indent=1))
