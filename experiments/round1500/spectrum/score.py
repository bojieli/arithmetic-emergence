from pathlib import Path
import json,csv
refs={(float(r['beta']),float(r['h']),float(r['dt'])):r for r in csv.DictReader(open('../../round1498/compensation/summary.csv')) if r['width']=='300'}
seen=set();checks=[];rows=[]
for f in sorted(Path('results/1403').glob('*/*.out')):
 _,h,d,_,pct,_=map(float,f.stem.split('_'))
 k=pct/100,h,d
 if k not in refs:continue
 assert k not in seen
 seen.add(k)
 r=refs[k];a,b=json.loads(f.read_text())
 checks.append(abs(a['net']-float(r['net'])))
 delta=max(abs(a[t]-b[t]) for t in a if t.startswith(('fraction','cross')))
 rows.append(dict(beta=k[0],h=h,dt=d,flag=delta>.01 or r['flag']=='True' or r['parent']=='True',delta=delta,**a))
assert max(checks,default=0)<1e-10
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0),'flagged',sum(r['flag'] for r in rows))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in sorted(rows,key=lambda x:(x['beta'],x['dt'],x['h'])):
  print(*[round(r[k],6) for k in ['beta','h','dt','fraction300','fraction600','fraction1200','period600','period1200','cross300','cross600','cross1200']],r['flag'])
