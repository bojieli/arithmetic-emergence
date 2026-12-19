import json,csv
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'));rows=[];pairs={}
for f in files:
 _,h,d,_,_,seed=f.stem.split('_')
 for r in json.loads(f.read_text()):
  key=(float(h),float(d),int(seed),r['site'])
  pairs.setdefault(key,{})[r['width']]=r
  rows.append(dict(h=h,dt=d,seed=seed,**r))
print(len(files),'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key,g in pairs.items():
  for width,r in g.items():
   print(key,width,r['valid'],r['miss'],r['odd']['ratio'],r['even']['ratio'],*[round(max(max(x[k]) for x in r['scores']),3) for k in ('raw','incident','late')])
  if len(g)==2 and all(r['valid'] for r in g.values()):
   print('matched',key,*[g[288][k]['ratio']/g[576][k]['ratio'] for k in ('odd','even')])
