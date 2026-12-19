from jobs import schedule
from pathlib import Path
import math,csv
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set()
rows=[]
controls=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 n,T,d,s=expected[f.name]
 z=[list(map(float,l.split())) for l in f.read_text().splitlines()]
 assert len(z)==6
 for i,(N,D,S,j,b,m,a,y,simple,mean,full,alt) in enumerate(z):
  assert (N,D,S,j,b)==(n,d,s,[8,11,8,9,10,11][i],[1,1,.75,1.5,.75,1.5][i])
  assert all(math.isfinite(x) and x>=0 for x in z[i]) and min(m,a,y)>0
  if i<2:
   if s==1:
    ref=next(Path('../../round1275/phase/results').glob(f'*/{n}_100_{d}_1_1.out'),None)
    if ref:
     q=list(map(float,ref.read_text().splitlines()[int(j-8)].split()))
     controls.extend(abs(v/w-1) for v,w in zip((y,m,a),q[-3:]))
   continue
  rows.append(dict(n=n,dt=d,seed=s,j=j,b=b,M=m,D=a,Y=y,simple=simple/m,mean=mean/m,full=full/y,alternate=alt/a,passed=mean/m<.05 and full/y<.05 and (simple/m<.1 or mean<=simple/2)))
print(len(seen),'of',len(expected),'batches',len(controls),'controls max relative',max(controls,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for n,d in sorted({(r['n'],r['dt']) for r in rows}):
  t=[r for r in rows if (r['n'],r['dt'])==(n,d)]
  print(n,d,sum(r['passed'] for r in t),'of',len(t),'worst simple,mean,full,alternate',*[f"{max(r[k] for r in t):.5g}" for k in ('simple','mean','full','alternate')])
 print('pass',sum(r['passed'] for r in rows),'of',len(rows),'simple misses >=10%',sum(r['simple']>=.1 for r in rows),'improved >=2x among misses',sum(r['simple']>=.1 and r['mean']<=r['simple']/2 for r in rows))
