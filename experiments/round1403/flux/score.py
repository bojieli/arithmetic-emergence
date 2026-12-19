from pathlib import Path
from jobs import schedule
import csv,json
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
files=sorted(Path('results').glob('*/*.out'))
assert len(expected)==24 and len({f.name for f in files})==len(files)
rows=[]
for f in files:
 _,h,d,_,pct,seed=expected[f.name]
 a=json.loads(f.read_text())
 ref=Path('../../round1370/lifetime')/f
 assert a['reference']==json.loads(ref.read_text())['sha256']
 for e,x in zip((0,.006),a['rows'],strict=True):
  assert x['overlap']<1e-8 and abs(x['inside']+x['outside']-x['cubic']-x['quartic'])<1e-12
  rows.append(dict(beta=pct/100,h=h,dt=d,eps=e,**x))
print(len(files),'of 24 batches',sum(x['flag'] for x in rows),'flagged')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for x in sorted(rows,key=lambda r:(r['beta'],r['h'],r['dt'],r['eps'])):
  print(*[x[k] for k in ('beta','h','dt','eps','flag','crossed','time','net','inside','outside','cubic','quartic','flux')])
