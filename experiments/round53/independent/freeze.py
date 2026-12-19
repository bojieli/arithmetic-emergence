from pathlib import Path
import math, json, hashlib
from itertools import accumulate
def phase(a):
 return list(accumulate([math.remainder(y-x,math.tau) for x,y in zip(a,a[1:])],initial=0.))
def interp(y,t):
 j=max(1,min(len(y)-3,int(t)))
 z=t-j
 return sum(y[j+k]*math.prod((z-b)/(k-b) for b in range(-1,3) if b!=k) for k in range(-1,3))
def freeze(stage):
 cfgs=[tuple(map(float,line.split())) for line in Path(stage+'.in').read_text().splitlines()]
 ref,centers={},{}
 with open(stage+'.txt') as f:
  for cfg in cfgs:
   isrest=cfg[5]%10==0
   rows=[]
   for t in range(601):
    line=f.readline()
    v=list(map(float,line.split()[:14 if isrest else 9]))
    assert tuple(v[:7])==cfg and abs(v[7]-.4*t)<1e-7
    rows.append(v)
   if isrest:ref[cfg]=[phase([v[col] for v in rows]) for col in [12,13]]
   else:centers[cfg]=[v[8] for v in rows]
  assert not f.readline()
 out=[]
 for cfg,x in centers.items():
  m,s,d,L,T,v,e=cfg
  c2=1+.01/s**2
  tracks=ref[(m,s,d,L,T,10*(v//10),e)]
  velocity=[math.remainder(z-y,L)/.4 for y,z in zip(x,x[1:])]
  ok=all(v*v<c2 for v in velocity)
  tau=list(accumulate([math.sqrt(max(0,1-v*v/c2)) for v in velocity],initial=0.))
  p=[[interp(y,t) for t in tau] for y in tracks]
  out.append(dict(cfg=cfg,velocity=velocity,valid=ok,proper=p,coordinate=tracks))
 return (json.dumps(out,separators=(',',':'),allow_nan=False)+'\n').encode()
if __name__=='__main__':
 import sys
 stage=sys.argv[1]
 name=stage+'_predictions.json'
 data=freeze(stage)
 with open(name,'xb') as f:f.write(data)
 digest=hashlib.sha256(data).hexdigest()
 Path(stage+'.sha256').write_text(digest+'  '+name+'\n')
 print(stage,digest)
