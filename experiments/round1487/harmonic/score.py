from pathlib import Path
import json,csv,statistics
seen=set();rows=[]
for p in Path('results').glob('*/*.out'):
 ref=Path('../../round1473/terminal')/p
 if not ref.exists():continue
 x=json.loads(p.read_text());old=json.loads(ref.read_text())
 k=x['h'],x['dt'],x['seed']
 assert k not in seen and len(x['rows'])==12
 seen.add(k)
 if len(seen)==1:print(x["norms"])
 for r in x['rows']:
  if r['scheme']=='filtered':
   b,=[v for v in old['rows'] if all(v[t]==r[t] for t in ('scheme','rule','noise'))]
   assert all(r[t]==v for t,v in b.items())
  rows.append(dict(h=k[0],dt=k[1],seed=k[2],prefix=x['prefix'],**r))
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['dt'],r['noise'],r['rule']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['noise'],r['rule'])==key]
  by={}
  for label in ['filtered','harmonic']:
   u={r['seed']:r for r in g if r['scheme']==label and r['covered']}
   by[label]=u
   if u:print(*key,label,len(u),sum(r['correct'] for r in u.values()),sum(r['cleanOK'] for r in u.values()),*[float('%.5g'%statistics.median(r[t] for r in u.values())) for t in ('error','clean','measurement')])
  a,b=by.values()
  print('wins',*[sum(b[i][t]<a[i][t] for i in a.keys()&b.keys()) for t in ('error','clean','measurement')])
