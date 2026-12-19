from returns import measured,calibration,wave
from infer import exact,recover_wave,candidates,expected
from acquire import truth,projected,emit
from fractions import Fraction as F
from decimal import Decimal as D
from collections import defaultdict
from pathlib import Path
import random,json,math
L=40
def moments_check(case):
 m,s,q=case
 adj=projected(*case,98172,ordered=True)
 b=truth(m,s,q)['b']
 now={0:1}
 values=[]
 for k in range(15):
  values.append(F(now.get(0,0),b**k))
  after=defaultdict(int)
  # Assign the exact physical couplings at the anonymous sender side.
  for u,v in now.items():
   for i,j in enumerate(adj(u)):after[j]+=v*(b if i<2 else 1)
  now=after
 assert values==measured(*case,14)
 return dict(case=case,numerators=[str(x) for x in values])
def cases():
 for s in [*range(3,22,2),25,27,35]:
  for m in range(1,s*s+1):
   if s*s%m==0:yield m,s,1
 for m,s,q in [(25,5,6),(25,5,5),(35,5,-3),(15,3,5),(25,5,0),(18,3,2),(45,9,3),(49,7,-2),(77,7,11)]:yield m,s,q
def main():
 rng=random.Random(125042)
 checks=[moments_check(t) for t in [(3,3,1),(9,3,2),(9,3,3),(5,5,0),(5,5,1),(25,5,6),(25,5,5),(12,3,1),(27,9,1)]]
 rows=[]
 totals={}
 for m,s,q in cases():
  truth0=truth(m,s,q)
  moments=measured(m,s,q,L)
  guess=exact(moments)
  assert guess['s']==s and guess['b']==truth0['b'] and truth0['d'] in guess['remaining']
  noisy=[]
  for j in [0,3,7]:
   cal=calibration(j)
   y=wave(moments,j)
   for p in [53,128,256,512]:
    delta=D(2)**-p
    noisy_record=[z+delta*rng.choice([-1,1])*D('.999') for z in y]
    recovered=recover_wave(noisy_record,cal,p)
    if recovered:
     assert all(truth0[k]==recovered[k] for k in ('s','b','d'))
    noisy.append([j,p,recovered])
    totals[j,p]=totals.get((j,p),0)+int(bool(recovered))
  rows.append(dict(case=(m,s,q),known=truth0,decoded=guess,noisy=noisy))
 print('counts',len(rows),len([t for t in rows if t['decoded']['first_unique']]),totals)
 print('last',[(t['case'],t['decoded']['first_unique']) for t in rows if t['decoded']['first_unique']!=t['known']['s']])
 pairs=[]
 for a,b in [((5,35,1),(7,35,1)),((3,3,0),(3,3,1)),((5,5,0),(5,5,1)),((3,9,1),(9,9,1)),((5,5,1),(25,5,1))]:
  m,n=measured(*a,L),measured(*b,L)
  t=next(i for i in range(L+1) if m[i]!=n[i])
  for j in [0,3,7]:
   y,z=wave(m,j),wave(n,j)
   lower=max(abs(u-v) for u,v in zip(y,z))/2
   need=math.floor(-math.log2(float(lower)))+1
   pairs.append(dict(a=a,b=b,t=t,diff=str(m[t]-n[t]),e=2**-j,ambiguity=float(lower),bits=need))
 print(pairs[:3])
 Path('local.json').write_text(json.dumps(dict(cases=rows,graph_checks=checks,pairs=pairs),indent=1)+'\n')
if __name__=='__main__':main()
