import csv,json,statistics
from pathlib import Path
base={(float(r['h']),int(r['seed']),float(r['eps'])):r for r in csv.DictReader(open('../../round1434/spatial/calibration.csv')) if r['table']=='pred'}
rows=[];seen=set()
for f in Path('results').glob('*/*/*.out'):
 a=json.loads(f.read_text())
 assert len(a)==9
 for r in a:
  k=r['h'],r['seed'],r['eps']
  assert (*k,r['power']) not in seen
  seen.add((*k,r['power']))
  if r['power']==2:
   b=base[k]
   for key in ['other','passed']:assert str(r[key])==b[key]
   for key in ['rate','gap']:assert (r[key] is None and b[key]=='') or abs(r[key]-float(b[key]))<1e-8
  rows.append(r)
print(len(rows)//9,'of 24 batches',sum(r['checks'] for r in rows),'checks',max((r['error'] for r in rows),default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['eps']) for r in rows}):
  g={(r['seed'],r['power']):r for r in rows if (r['h'],r['eps'])==k}
  seeds={s for s,p in g}
  valid=[s for s in seeds if g[s,2]['gap'] is not None]
  wins=sum(g[s,2]['gap']<min(g[s,1]['gap'],g[s,4]['gap']) for s in valid)
  print(*k,len(seeds),len(valid),wins,*[(p,sum(g[s,p]['passed'] for s in seeds),statistics.median(g[s,p]['gap'] for s in valid) if valid else None) for p in [1,2,4]])
