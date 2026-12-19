from pathlib import Path
import json,csv
rows=[];seen=set()
for f in sorted(Path('results').glob('*/*.out')):
 ref=Path('../../round1577/joint')/f
 if not ref.exists():continue
 assert f.name not in seen
 seen.add(f.name)
 for r,b in zip(json.loads(f.read_text()),json.loads(ref.read_text()),strict=True):
  assert all(r[k]==b[k] for k in ['seed','h','eps','unequal','old'])
  r['previous']=b['joint']
  r['fallback']=b.get('stage')
  r['near']=r['initial'] is not None and abs(r['initial']-1)<.03
  rows.append(r)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['eps'],r['unequal']) for r in rows}):
  g=[r for r in rows if (r['h'],r['eps'],r['unequal'])==k]
  print(k,len(g),*[sum(r[j] for r in g) for j in ['near','accepted','exact','joint']],[(r['seed'],r['initial'],r['condition']) for r in g], 'lost',[r['seed'] for r in g if r['previous'] and not r['joint']])
