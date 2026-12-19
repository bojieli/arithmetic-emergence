from pathlib import Path
import json,csv,statistics
seen=set();rows=[];checks=0
for p in sorted(Path('results').glob('*/*.out')):
 ref=Path('../../round1472/anchor')/p
 common=Path('../../round1487/harmonic')/p
 if not ref.exists() or not common.exists():continue
 x=json.loads(p.read_text());old=json.loads(ref.read_text())
 k=x['h'],x['dt'],x['seed']
 assert k not in seen and len(x['rows'])==18
 seen.add(k)
 for r in x['rows']+[v for v in json.loads(common.read_text())['rows'] if v['scheme']=='harmonic']:
  if r['scheme']=='independent':
   b,=[v for v in old['rows'] if all(v[t]==r[t] for t in ('scheme','rule','noise'))]
   assert all(r[t]==v for t,v in b.items())
   checks+=1
  rows.append(dict(h=k[0],dt=k[1],seed=k[2],**r))
print(len(seen),'of 24 batches',checks,'checks')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['dt'],r['noise'],r['rule']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['noise'],r['rule'])==key]
  by={}
  for label in ['independent','terminal','four','harmonic']:
   s=[r for r in g if r['scheme']==label]
   u={r['seed']:r for r in s if r['covered']}
   by[label]=u
   print(*key,label,len(s),len(u),sum(r['cleanOK'] for r in u.values()),*[float('%.6g'%statistics.median(r[t] for r in u.values())) if u else None for t in ('error','clean','measurement')])
  for label in ['terminal','harmonic']:
   a,b=by[label],by['four']
   ids=a.keys()&b.keys()
   print('four vs',label,len(ids),*[sum(b[i][t]<a[i][t] for i in ids) for t in ('error','clean','measurement')])
