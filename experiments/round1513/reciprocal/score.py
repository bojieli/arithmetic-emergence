import csv,json,statistics
from pathlib import Path
rows=[];seen=set()
for f in sorted(Path('results').glob('*/*/*.out')):
 ref=Path('../../round1512/force')/f.with_suffix('.json')
 if not ref.exists():continue
 prior=json.loads(ref.read_text())
 run=int(f.parts[1])
 _,h,dt,_,c,s=map(float,f.stem.split('_'))
 k=run,h,int(c) if run==1479 else -1,int(s)
 assert k not in seen
 seen.add(k)
 entries=json.loads(f.read_text())
 assert len(entries)==len({(x['eps'],x['method']) for x in entries})==9
 for x in entries:
  old=prior[[.003,.006,.01].index(x['eps'])]
  for label in ['lam','B']:assert x[label]==old[label] or abs(x[label]-old[label])<1e-8
  if x['method']=='directed':
   assert x['ok']==old['accepted'] and x['inferred']==old['inferred']
   if x['ok']:assert x['exact']==old['exact']
  rows.append(dict(run=run,h=h,code=k[2],seed=k[3],lost=old['inferred'] and not x['inferred'],**x))
print(len(seen),'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 def key(r):return r['run'],r['h'],r['code'],r['eps'],r['method']
 for k in sorted(set(map(key,rows))):
  g=[r for r in rows if key(r)==k]
  def med(field):
   a=[r[field] for r in g if r[field]!=None]
   return statistics.median(a) if a else None
  print(*k,len(g),sum(r['exact'] for r in g),sum(r['ok'] and not r['exact'] for r in g),sum(r['inferred'] for r in g),sum(r['lost'] for r in g),med('miss'),med('margin'))
