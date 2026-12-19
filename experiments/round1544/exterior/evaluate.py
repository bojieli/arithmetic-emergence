import csv,sys,numpy as np
from pathlib import Path
base=Path('../../round1542/current')
sys.path.insert(0,str(base))
from score import windows
def measure(y,m):
 i,o,f=windows(y,m).T
 g=i+o
 actual=abs(i+f)+abs(o-f)-abs(g)
 approx=abs(g+f)+abs(f)-abs(g)
 bound=2*abs(o)
 neutral=abs(f)+np.maximum(0,abs(f)-abs(g))
 sign=np.sign(f)*np.sign(g)*np.minimum(abs(f),abs(g))
 assert np.max(abs(actual-approx)-bound)<1e-12
 assert np.max(abs(approx-neutral-sign))<1e-12
 assert np.max(abs(neutral-(approx+abs(g-f)+abs(f)-abs(g))/2))<1e-12
 return np.array([v.sum()/m for v in (actual,approx,bound,neutral,sign)])
def key(r):return tuple(float(r[k]) for k in ['beta','h','dt','radius'])
refs={key(r):r for r in csv.DictReader(open(base/'summary.csv'))}
merged={key(r):r for r in csv.DictReader(open('../../round1543/merging/summary.csv'))}
checks=[];rows=[]
for path in sorted((base/'results/1506').glob('*/*.out')):
 _,h,d,_,pct,_=map(float,path.stem.split('_'))
 k=pct/100,h,d
 if k+(96,) not in merged:continue
 arrays=np.fromfile(path,dtype='<f8').reshape(4,2,7500,3)
 for radius,(y,z) in zip([12,24,48,96],arrays):
  ref=refs[k+(radius,)];old=merged[k+(radius,)]
  a,b=measure(y,75),measure(y,150)
  delta=max(abs(a-measure(z,75)).max(),abs(b-measure(z,150)).max())/max(a[0]+b[0],1e-14)
  actual,pred,_,neutral,sign=a-b
  checks.extend([abs(a[0]-float(ref['comp'])),abs(b[0]-float(ref['comp600'])),abs(actual-float(old['drop']))])
  limit=a[2]+b[2]
  assert abs(actual-pred)<=limit+1e-12
  rows.append(dict(beta=k[0],h=h,dt=d,radius=radius,actual=actual,prediction=pred,neutral=neutral,sign=sign,bound=limit,relativeBound=limit/max(abs(actual),1e-14),relativeError=abs(actual-pred)/max(abs(actual),1e-14),quad=delta,flag=bool(old['flag']=='True' or delta>.01)))
assert max(checks,default=0)<1e-8
print(len(rows)//4,'of 24 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*r.values())
