from pathlib import Path
import csv,json,collections
files=list(Path('results').glob('1344/*/*.out'))
rows=[];g=collections.defaultdict(list);seen=set()
for f in sorted(files):
 a=json.loads(f.read_text())
 assert len(a) in [2,4,6]
 for r in a:
  k=tuple(r[j] for j in ['h','dt','noise','seed','b'])
  assert k not in seen
  seen.add(k);g[k[:3]].append(r);rows.append(r)
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,a in sorted(g.items()):
  print(k,len(a)//2,'paired seeds passing both',len(set(x['seed'] for x in a)-set(x['seed'] for x in a if not x['passed'])))
  print({j:max(r[j] for r in a) for j in ['raw','individual','pair','final','incident','linear','quadratic','incident_late','linear_late','quadratic_late']})
