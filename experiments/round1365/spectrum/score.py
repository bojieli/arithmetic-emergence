import csv,json,collections,statistics
from pathlib import Path
files=sorted(Path('results/1357').glob('*/*.out'))
rows=[r for f in files for r in json.loads(f.read_text())]
print(len(files),'of 24 batches')
groups=collections.defaultdict(list)
for r in rows:groups[r['h'],r['dt'],r['eps'],r['end']].append(r)
if rows:
 assert len(rows)==4*len(files)
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 keys='w peak power twice reverse slow mass fraction'.split()
 print('medians',*keys)
 for k,g in sorted(groups.items()):
  if k[2]==0:assert all(all(x[s]==g[0][s] for s in keys) for x in g)
  print(k,len(g),*[f'{statistics.median(x[s] for x in g):.7g}' for s in keys])
