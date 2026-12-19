from pathlib import Path
import json,csv
refs={(float(r['beta']),float(r['h']),float(r["dt"]),int(r["width"])):r for r in csv.DictReader(open('../../round1499/origins/summary.csv'))}
seen=set();checks=[];rows=[]
for f in sorted(Path('results/1403').glob('*/*.out')):
 _,h,d,_,pct,_=map(float,f.stem.split('_'))
 k=pct/100,h,d
 if k+(300,) not in refs:continue
 assert k not in seen
 seen.add(k)
 a,b=json.loads(f.read_text())
 flags=[]
 for j,w in enumerate([300,600,1200]):
  ref=refs[k+(w,)]
  flags.append(ref['flag']=='True')
  checks.append(abs(float(ref['median'])-a['full'][j]))
 for label,v in a.items():
  delta=max(abs(x-y) for x,y in zip(v,b[label]))
  rows.append(dict(beta=k[0],h=h,dt=d,removed=label,m300=v[0],m600=v[1],m1200=v[2],gap=v[1]-v[0],delta=delta,flag=any(flags) or delta>.01))
assert max(checks,default=0)<1e-9
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0),'flagged rows',sum(r['flag'] for r in rows))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:
  print(r['beta'],r['h'],r['dt'],r['removed'],*[round(r[k],6) for k in ['m300','m600','m1200','gap']],r['flag'])
