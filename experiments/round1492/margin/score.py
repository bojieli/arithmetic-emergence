from pathlib import Path
import json,csv,statistics
rows=[];seen=set();checks=0
for f in sorted(Path('results').glob('*/*.out')):
 ref=Path('../../round1491/radial')/f
 if not ref.exists():continue
 a=json.loads(f.read_text());b=json.loads(ref.read_text())
 key=a['h'],a['dt'],a['seed']
 assert key==(b['h'],b['dt'],b['seed']) and key not in seen
 seen.add(key)
 for noise in [1e-6,1e-5]:
  for end in [4,16,64,300,1200]:
   g=[r for r in a['rows'] if r['noise']==noise and r['end']==end]
   assert len(g)==2 and {r['side'] for r in g}=={0,2}
   for r in g:
    old,=[s for s in b['rows'] if s['method']=='center' and s['noise']==noise and s['side']==r['side'] and s['end']==end]
    assert r['wrong']==old['wrong'] and r['nearest']==old['nearest']
    checks+=1
   rows.append(dict(h=key[0],dt=key[1],seed=key[2],noise=noise,end=end,exact=not any(r['wrong'] for r in g),lower=min(r['lower'] for r in g),upper=min(r['upper'] for r in g),residual=max(r['residual'] for r in g)))
print(len(seen),'of 24 batches',checks,'checks',max((r['residual'] for r in rows),default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 def key(r):return r['h'],r['dt'],r['noise'],r['end']
 for k in sorted(set(map(key,rows))):
  g=[r for r in rows if key(r)==k]
  print(*k,len(g),*[sum(r['exact'] and r['lower']>v*k[2] for r in g) for v in [0,1,2]],*[round(statistics.median(r[t]/k[2] for r in g),4) for t in ['lower','upper']])
