import math,random,json
from pathlib import Path
from math import fsum,log2,sqrt
from functools import cache
@cache
def weights(M):
 r=[1]
 for _ in range(12):
  acc=0;t=[]
  for i in range(len(r)+M-1):
   acc+=(r[i] if i<len(r) else 0)-(r[i-M] if i>=M else 0)
   t.append(acc)
  r=t
 assert sum(r)==M**12 and r[::-1]==r
 a=r[len(r)//2:]
 return [x*(2 if i else 1)/M**12 for i,x in enumerate(a)]
def dot(a,b):return fsum(x*y for x,y in zip(a,b))
def est(x,y):
 return log2(x/y) if min(x,y)>0 else None
def decode(record):
 assert len(record)==283
 s=[dot(weights(m),record) for m in [6,12,24,48]]
 return dict(S=s,estimates=[est(x,y) for x,y in zip(s,s[1:])])
def load():
 out={}
 for line in Path('records.txt').read_text().splitlines():
  k,*x=line.split()
  out[k]=decode(list(map(float,x)))
 return out
if __name__=='__main__':
 observed=load()
 # The decoder does not see this manifest.
 from cases import manifest
 rng=random.Random(871226);truth=manifest()
 assert sorted(truth)==sorted(observed)
 P,Q=weights(24),weights(48)
 a=sqrt(dot(P,P));b=dot(P,Q)/a;c=sqrt(dot(Q,Q)-b*b)
 for k,r in observed.items():
  t=truth[k];target=t['d']+{0:0,1:-1,2:2}[t['mode']]
  tol=.25 if t['mode']==2 else .12
  s=r['estimates'][-1]
  r.update(t,target=target,passed=(s!=None and abs(s-target)<tol))
  y,z=r['S'][-2:];scores=[]
  for sd in [1e-12,1e-10,1e-8,1e-6]:
   correct=abstain=0
   for i in range(1000):
    j,l=rng.gauss(0,sd),rng.gauss(0,sd)
    e=est(y+a*j,z+b*j+c*l)
    if e==None:abstain+=1
    elif round(e)==target:correct+=1
   scores.append(dict(sd=sd,correct=correct,abstain=abstain))
  r['noise']=scores
  print(k,t['mode'],t['d'],'%.4g'%z,' '.join('nan' if e is None else '%.5f'%e for e in r['estimates']),r['passed'],[v['correct'] for v in scores])
 Path('passive.json').write_text(json.dumps(observed,indent=1,allow_nan=False)+'\n')
