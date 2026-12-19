from pathlib import Path
import json,csv
refs={(float(r['beta']),float(r['h']),float(r["dt"]),int(r["width"])):r for r in csv.DictReader(open('../../../round1499/origins/summary.csv'))}
seen=set();checks=[];rows=[]
for f in sorted(Path('results/1403').glob('*/*.out')):
 _,h,d,_,pct,_=map(float,f.stem.split('_'))
 k=pct/100,h,d
 if k+(300,) not in refs:continue
 assert k not in seen
 seen.add(k)
 a,b=json.loads(f.read_text())
 for x,y in zip(a,b):
  w=int(x[0]);flags=[]
  for j,width in enumerate([w,2*w]):
   ref=refs[k+(width,)]
   checks.append(abs(float(ref['median'])-x[1+j]))
   flags.append(ref['flag']=='True')
  delta=max(abs(i-j) for i,j in zip(x[1:7],y[1:7]))
  rows.append(dict(beta=k[0],h=h,dt=d,**dict(zip('width before after increased rise numerator denominator oldA newA s t'.split(),x)),delta=delta,flag=any(flags) or delta>.01))
assert max(checks,default=0)<1e-9
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0),'flagged rows',sum(r['flag'] for r in rows))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*[round(x,6) for x in r.values()])
