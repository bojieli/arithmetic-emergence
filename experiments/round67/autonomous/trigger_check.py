"""Independent trigger counts from geometry, plus a retrospective threshold sensitivity check."""
import math,cmath,json
from functools import lru_cache
from pathlib import Path
@lru_cache(None)
def rows(center):
 # W integer values near the source, negative x and y wrap by a multiple of 5.
 out=[]
 for w in range(math.floor(center)-51,math.floor(center)+52):
  for x in range(-50,51):
   left=(100+1e-9)/.04-(w-center)**2-x*x
   if left<0:continue
   out.append((x,w,int(math.sqrt(left))))
 return out
@lru_cache(None)
def support(center):
 return sum(2*y+1 for x,w,y in rows(center))
@lru_cache(None)
def counter_uniform(center,a,j):
 total=0
 for x,w,y in rows(center):
  c=math.cos(math.tau*((a*x+j)%5)/5)
  square=10*math.log(1e5*c*c)/.04-x*x-(w-center)**2
  if square<=0:continue
  n=min(y,math.ceil(math.sqrt(square))-1)
  total+=2*n+1
 return total
def test(panel):
 rule=panel['rule'];centers=panel['records'][0]['centers'][:2]
 out=[]
 for c in panel['events']:
  expected=[]
  for k,ctr in enumerate(centers):
   present=c['mode'] in ((0,1,2) if k==0 else (0,1,3))
   first=support(ctr) if present else 0
   second=counter_uniform(ctr,c['a'],c['phase']) if present and rule=='A' else 0
   expected.extend((first,second))
  expected.append(0)
  assert c['events']==expected,(expected,c)
  out.append(expected)
 z=dict(rule=rule,speed=panel['speed'],checked=len(out),reference_centers=centers,b=[support(x) for x in centers],
        a_range=[[min(counter_uniform(x,a,j) for a in range(1,5) for j in range(5)),max(counter_uniform(x,a,j) for a in range(1,5) for j in range(5))] for x in centers],
        first_events=sum(q[0]+q[2] for q in out),premature=sum(q[1]+q[3] for q in out))
 print(z);return z
if __name__=='__main__':
 z=json.loads(Path('results.json').read_text())
 tests=[test(v) for v in z['panels'] if v['events']]
 threshold=math.sqrt(1e-9)
 minimum=.01*math.exp(-5)/math.sqrt(2)
 def active(a):
  v=[math.sqrt(2)*a*math.cos(math.tau*i/5) for i in range(5)]
  return sum((x-sum(v)/5)**2 for x in v)/5>1e-9
 margin=minimum-threshold
 assert active(minimum-.9999*margin) and not active(minimum-1.0001*margin)
 assert not active(.9999*threshold) and active(1.0001*threshold)
 Path('trigger_check.json').write_text(json.dumps(dict(checks=tests,threshold=threshold,minimum=minimum,margin=margin),indent=1)+'\n')
