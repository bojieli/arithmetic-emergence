from jobs import schedule
from pathlib import Path
from collections import defaultdict
from statistics import median
import math,csv
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();checks=[];rows=[];groups=defaultdict(list);censored=0
old={f.name:f for f in Path('../../round1268/band/results').glob('*/*.out')}
for f in sorted(Path('results').glob('*/*.out')):
 n,T,d,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 lines=f.read_text().splitlines()
 assert len(lines)==960
 traces=defaultdict(list)
 for k,line in enumerate(lines):
  *keys,peak,signed,init=map(float,line.split())
  h=k%96;m=[1,2,7,8][h//24];e=3+3*(h//8%3);j=6+h//2%4;sign=(-1)**h;t=(k//96+1)*100
  assert keys==[n,t,d,seed,m,e,j,sign]
  assert math.isfinite(peak) and abs(signed)<=peak and init>0
  a=traces[m,e,j,sign]
  assert not a or peak>=a[-1][0]
  a.append((peak,signed,init))
  if seed==1 and sign==1 and j==6 and t in [100,1000]:
   ref=old.get(f'{n}_{t}_{d}_1_{e}_0.out')
   if ref:
    target=float(ref.read_text().splitlines()[-96+8*m+3].split()[-1])
    checks.append(abs(peak/target-1))
 for m in [1,2,7,8]:
  for e in [3,6,9]:
   allp=[]
   for j in range(6,10):
    a,b=traces[m,e,j,1],traces[m,e,j,-1]
    assert len(a)==len(b)==10 and all(x[2]==y[2] for x,y in zip(a,b))
    allp.append(dict(positive=a[-1][0],negative=b[-1][0],sampled=max(abs(x[1]) for x in a),even=max(abs(x[1]+y[1])/2 for x,y in zip(a,b)),odd=max(abs(x[1]-y[1])/2 for x,y in zip(a,b))))
   for j,(a,b) in enumerate(zip(allp,allp[1:]),6):
    for kind,v in a.items():
     if min(v,b[kind])<=1e-285:censored+=1;continue
     p=math.log2(v/b[kind])
     rows.append(dict(n=n,dt=d,seed=seed,mode=m,e=e,j=j,kind=kind,peak=v,p=p))
     if seed!=1 and e==6 and j==8:groups[n,d,m,kind].append(p)
print(len(seen),'of 72 batches, overlaps',len(checks),'max discrepancy',max(checks,default=None),'censored',censored)
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for (n,d,m,k),v in sorted(groups.items()):
  target=5 if m in (1,8) else 7
  if k in ('positive','negative') or m==2:print(n,d,m,k,len(v),min(v),median(v),max(v),'flag',abs(median(v)-target)>.1)
 assert max(checks,default=0)<1e-8
