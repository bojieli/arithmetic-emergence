from pathlib import Path
import json,csv
refs={(float(x['h']),float(x['dt']),x['arm'],round(float(x['beta'])*100),float(x['eps'])):x for x in csv.DictReader(open('../../round1378/budget/summary.csv')) if x['branch']=='pair'}
rows=[]
for p in sorted(Path('results').glob('*/*/*.out')):
 _,h,d,_,code,_=map(float,p.stem.split('_'))
 for r in json.loads(p.read_text()):
  k=h,d,'central' if code<100 else 'ordinary',int(code)%100,r['eps']
  if k not in refs:continue
  r.update(h=h,dt=d,arm=k[2],pct=k[3],closure=float(refs[k]['closure']),valid=refs[k]['valid'])
  r['passTest']=r['minimum']<.05 and r['fine16']<r['coarse']/10
  rows.append(r)
print(len(rows)//2,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:
  if r['closure']>10:print(*r.values())
