from pathlib import Path
import csv,json
rows=[];seen=set()
for f in sorted(Path('results').glob('*/*/*.out')):
 source=int(f.parts[1])
 ref=Path('../../round1583/projection/results')/f.parent.name/f.name if source==1566 else Path('../../round1578/interior/results')/f.parent.name/f.name
 if not ref.exists():continue
 assert (source,f.name) not in seen
 seen.add((source,f.name))
 base=json.loads(ref.read_text())
 for r,b in zip(json.loads(f.read_text()),base if source==1566 else base['rows'],strict=True):
  assert all(r[k]==b[k] for k in ['h','eps','seed','unequal'])
  if source==1566:
   assert r['first']==b['accepted']
   assert r['initial']==b['initial'] or abs(r['initial']-b['initial'])<1e-8
   if r['first']:assert r['joint']==b['joint']
  else:assert r['target']==b['target']
  r['prior']=b['joint'] if source==1566 else b['joint']['passed']
  rows.append(r)
print(len(seen),'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 def key(r):return r['source'],r['h'],r['eps'],r['target']
 for k in sorted(set(map(key,rows))):
  g=[r for r in rows if key(r)==k]
  a,b=[{r['seed'] for r in g if r['unequal']==i and r['joint']} for i in (0,1)]
  print(k,len(g),*[sum(r[c] for r in g) for c in ['prior','first','retry','recovered','accepted','exact','joint']],'pairs',sorted(a&b),'losses',[(r['seed'],r['unequal']) for r in g if r['prior'] and not r['joint']])
