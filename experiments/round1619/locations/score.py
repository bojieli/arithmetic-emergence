from pathlib import Path
import json,csv
files=sorted(Path('results').glob('*/*/*.out'))
rows=[r for f in files for r in json.loads(f.read_text())]
assert len(rows)==15*len(files)
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for x in rows:
  if x['end']==19200:print(x['seed'],x['h'],x['dt'],x['lam'],round(x['retention'],7),*[round(x[k],3) for k in ('core','sensor','exact','pooled','exactBound')])
