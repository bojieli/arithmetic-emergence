from pathlib import Path
import json,csv,statistics
rows=[];seen=set()
for f in sorted(Path('results/1434').glob('*/*.out')):
 prev=Path('../../round1514/sparse')/f
 if not prev.exists():continue
 refs={r['eps']:r for r in json.loads(prev.read_text()) if r['method']=='sparse'}
 for x in json.loads(f.read_text()):
  k=x['h'],x['seed'],x['eps']
  assert k not in seen
  seen.add(k)
  ref=refs[x['eps']]
  assert x['accepted']==ref['ok']
  if x['accepted']:
   assert x['exact']==ref['exact'] and (x['exact'] and x['old']['ok'])==ref['inferred']
   assert abs(x['lam']-ref['lam'])<1e-8 and abs(x['B']-ref['B'])<1e-8
  for method in ('old','delayed','new'):
   r=x.get(method,{})
   rows.append(dict(h=k[0],seed=k[1],eps=k[2],method=method,accepted=x['accepted'],exact=x['exact'],passed=x['exact'] and r['ok'],**r))
print(len(seen)//3,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for h,e in sorted({(r['h'],r['eps']) for r in rows}):
  for method in ('old','delayed','new'):
   g=[r for r in rows if (r['h'],r['eps'],r['method'])==(h,e,method)]
   a=[r for r in g if r['accepted']]
   print(h,e,method,len(g),len(a),sum(r['exact'] for r in g),sum(r['passed'] for r in g),*[fn(v) if (v:=[r[c] for r in a if r[c] is not None]) else None for c,fn in [('bias',statistics.median),('worst',max),('corr',min)]])
