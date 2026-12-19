"""Validate capacity against named controlled moves after blind inference."""
from pathlib import Path
from math import gcd
import json,random
from functools import lru_cache

def apparatus(m,s,q,seed):
 h=gcd(m,q*s*s)
 a=gcd(m,q*s)
 randomizer=random.Random(seed)
 # choose a W layer. Neither of the transverse controls changes W.
 size=s*s*h
 perm=list(range(size));randomizer.shuffle(perm)
 inv=[0]*size
 for i,v in enumerate(perm):inv[v]=i
 @lru_cache(None)
 def step(site,control):
  j,z=divmod(inv[site],h)
  x,y=divmod(j,s)
  if abs(control)==1:x=(x+control)%s
  else:
   y=(y+control//2)%s
   z+=control//2*q*x
  return frozenset(perm[(x*s+y)*h+u] for u in range(z%a,h,a))
 def apply(support,control):
  # The first controlled step creates a uniform support, and each later
  # step from any member of that support generates the same distribution.
  targets={step(i,control) for i in support}
  assert len(targets)==1
  return targets.pop()
 return apply

def test(d,move):
 def rect(state,x,y):
  for command,length in [(1,x),(2,y),(-1,x),(-2,y)]:
   for _ in range(length):state=move(state,command)
  return state
 start=move(move(frozenset([0]),1),-1)
 known={start:0}
 next_state=start
 for i in range(1,d+1):
  next_state=rect(next_state,1,1)
  if i<d:
   assert next_state not in known
   known[next_state]=i
  else:assert next_state==start
 return sum(known.get(rect(start,x,y))==x*y%d for x in range(d) for y in range(d))
if __name__=='__main__':
 rows=[]
 for case in json.loads(Path('graph.json').read_text())['projected']:
  d=case['result']['d']
  move=apparatus(*[case[k] for k in ['m','s','q','seed']])
  correct=test(d,move)
  assert correct==d*d
  rows.append(dict(seed=case['seed'],d=d,products=correct))
 print(len(rows),sum(row['products'] for row in rows))
 Path('commutator.json').write_text(json.dumps(rows,indent=1)+'\n')
