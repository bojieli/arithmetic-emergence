from pathlib import Path
import json,csv
refs={(float(r['beta']),float(r['h']),float(r['dt'])):r for r in csv.DictReader(open('../../round1500/spectrum/summary.csv'))}
seen=set();checks=[];rows=[]
for f in sorted(Path('results/1403').glob('*/*.out')):
 _,h,d,_,pct,_=map(float,f.stem.split('_'))
 k=pct/100,h,d
 if k not in refs:continue
 assert k not in seen
 seen.add(k)
 r=refs[k];a,b=json.loads(f.read_text())
 for key in ['norm300','norm600','norm1200','peak','long']:
  expected=float(r[dict(peak='period600',long='fraction600').get(key,key)])
  checks.append(abs(b[key]-expected)/max(abs(expected),1e-10))
 rows.append(dict(beta=k[0],h=h,dt=d,flag=r['flag']=='True',panelpeak=b['peak'],**a))
assert max(checks,default=0)<1e-9
print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0),'flagged',sum(r['flag'] for r in rows))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in sorted(rows,key=lambda x:(x['beta'],x['dt'],x['h'])):
  print(*[round(r[k],7) for k in ['beta','h','dt','panelpeak','peak','gain','short','middle','long','fast']],r['flag'])
