import json,csv
from pathlib import Path
rows=[r for f in Path('results/1334').glob('*/*.out') for r in json.loads(f.read_text())]
assert len({(r['seed'],r['rep']) for r in rows})==len(rows)==16
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
for rep in [1,2]:
 g=[r for r in rows if r['rep']==rep]
 print(rep,*[sum(r[c] for r in g) for c in ['prior','accepted','exact','speed']],max((abs(r['value']-.3125) for r in g if r['exact']),default=None))
 for r in g:
  if not r['exact']:print(r)
