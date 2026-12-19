import json,csv
from pathlib import Path
rows=[]
for f in sorted(Path('results/1560').glob('*/*.out')):
 g=json.loads(f.read_text())
 assert len(g)==10
 for i,r in enumerate(g):
  assert r['target']==[.3125,.4375,.53125,.59375,.65625][i//2] and r['noise']==[1e-6,1e-5][i%2]
  assert r['joint']==(r['physical'] and r['identified'] and r['timing'])
  assert not r['joint'] or r['late']
  rows.append(r)
assert len({tuple(r[k] for k in ['seed','h','dt','noise','target']) for r in rows})==len(rows)
print(len(rows)//10,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 def key(r):return r['h'],r['dt'],r['noise'],r['target']
 for k in sorted(set(map(key,rows))):
  g=[r for r in rows if key(r)==k]
  print(*k,len(g),*[sum(r[c] for r in g) for c in ['first','accepted','exact','inferred','identified','readout','timing','late','physical','baseline','joint']],sum(r['accepted'] and abs(r['value']-r['target'])<.001 for r in g))
