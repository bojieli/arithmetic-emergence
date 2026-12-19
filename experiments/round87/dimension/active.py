from math import log2
from pathlib import Path
from random import Random
import json
def decode(p,q):
 return log2(p/q) if min(p,q)>0 else None
def load():
 data={}
 for line in Path('active.txt').read_text().splitlines():
  k,*v=line.split()
  a,b,x,xg,c,d,y,yg=map(float,v)
  data[k]=dict(D=[x,y],norms=[a,b,c,d],check=[xg,yg],estimate=decode(a*x,c*y))
 return data
if __name__=='__main__':
 data=load()
 from holdout import collection
 m=collection()
 assert set(m)==set(data)
 rng=Random(871229)
 for k,q in data.items():
  v=m[k];goal=v['d']+{0:0,1:-1,2:2}[v['mode']]
  est=q['estimate']
  q.update(v,target=goal,passes=est is not None and abs(est-goal)<.12)
  a,b,c,d=q['norms'];x,y=q['D']
  scores=[]
  for mode,(p,r) in enumerate(((a,c),(b,d))):
   noise=[]
   for sd in [1e-10,1e-9,1e-8,1e-7,1e-6]:
    ok=abstain=0
    for j in range(1000):
     z=decode(a*x+rng.gauss(0,sd)*p,c*y+rng.gauss(0,sd)*r)
     if z==None:abstain+=1
     elif round(z)==goal:ok+=1
    noise.append(dict(sd=sd,ok=ok,abstain=abstain))
   scores.append(noise)
  q['peak'],q['euclidean']=scores
  if k.startswith('h') or v['mode']:print(k,goal,'%.4g'%y,est,[j['ok'] for j in scores[0]],[j['ok'] for j in scores[1]])
 Path('active.json').write_text(json.dumps(data,indent=1,allow_nan=False)+'\n')
 print('max discrepancy',max(abs(r/s-1) for q in data.values() if not q['mode'] for r,s in zip(q['D'],q['check'])))
