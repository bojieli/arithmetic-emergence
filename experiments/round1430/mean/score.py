from pathlib import Path
import json,csv
ref={(float(x['h']),float(x['dt']),float(x['beta']),float(x['eps'])):float(x['signed']) for x in csv.DictReader(open('../../round1404/persistence/summary.csv')) if x['T']=='30000'}
rows=[];checks=[]
for f in sorted(Path('results').glob('1403/*/*.out')):
 _,h,d,_,pct,_=map(float,f.stem.split('_'))
 parent=json.loads((Path('../../round1403/flux/results')/f.parent.name/f.name).read_text())['rows']
 for i,x in enumerate(json.loads(f.read_text())):
  if i<2:checks.append(abs(x['trap']-ref[h,d,pct/100,[0,.006][i]]))
  rows.append(dict(beta=pct/100,h=h,dt=d,parentFlag=any(r['flag'] for r in parent),**x))
assert max(checks,default=0)<1e-8
assert len(rows)==len(set((r['beta'],r['h'],r['dt'],r['label']) for r in rows))
print(len(rows)//3,'of 24 batches',len(checks),'checks',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:
  if r['label']=='excess':print(*(r[k] for k in ('beta','h','dt','parentFlag','flag','net','inside','outside','cubic','quartic','cancel')))
